"""The OpenFeature Provider Conformance Suite against this provider.

The suite is Appendix F of the OpenFeature specification: the same Gherkin scenarios, against the
same canonical flag set, that every other language's provider TCK runs. See
https://github.com/open-feature/spec/issues/417.

**This module skips unless the TCK is installed.** `openfeature-tck` is not on PyPI yet -- it
currently lives in `open-feature/python-sdk-contrib` under `tools/openfeature-tck`. So the suite is
opt-in rather than part of the default `pytest` run:

    pip install -e /path/to/python-sdk-contrib/tools/openfeature-tck
    pytest tests/test_provider_conformance.py

It skips cleanly otherwise, so it costs the normal test run nothing.

The backend is a container described by `tests/tck/docker-compose.yaml`:
https://github.com/aepfli/flagsmith-tck-testbed -- the Flagsmith Edge Proxy with a launchpad
implementing the TCK's control API in place of the Flagsmith API. The evaluation engine under test
is real; only the delivery of the environment document is synthetic. The suite owns the stack: it
starts Compose once, discovers the dynamically mapped host ports, builds the HTTP control against
the control API and tears everything down.

Results at the time of writing: **28 passed, 5 failed, 23 skipped** of 56. The Go, Java and JavaScript
Flagsmith providers score 35/2/19, 24/12/20 and 19/14/23 against the same container. Two of the
five failures are defects in this provider, and they are noted inline below.
"""

from __future__ import annotations

import pytest

pytest.importorskip(
    "openfeature.contrib.tools.tck",
    reason=(
        "openfeature-tck is not installed. It is not published to PyPI yet; install it from "
        "open-feature/python-sdk-contrib (tools/openfeature-tck) to run the conformance suite."
    ),
)

from openfeature.contrib.tools.tck import (  # noqa: E402
    Capability,
    ComposeBackend,
    KnownDeviation,
    RunningBackend,
    TckConfig,
    feature_paths,
)
from pytest_bdd import scenarios  # noqa: E402

from flagsmith import Flagsmith  # noqa: E402

from openfeature_flagsmith.provider import FlagsmithProvider  # noqa: E402

# Fixed by the testbed. The control API has no way to communicate connection parameters -- POST
# /start returns a bare 200 with no body -- so every adoption hardcodes these, exactly as a flagd
# adoption hardcodes a port.
SERVER_SIDE_KEY = "ser.provider-tck-server-key"

PROXY_PORT = 8000


@pytest.fixture(scope="session")
def compose_backend() -> ComposeBackend:
    """Describe the stack; the suite starts it, discovers its ports and tears it down."""
    return ComposeBackend(
        compose_file="tests/tck/docker-compose.yaml",
        backend_ports=[PROXY_PORT],
        startup_timeout=90.0,
    )


@pytest.fixture(scope="session")
def tck_config(tck_backend: RunningBackend) -> TckConfig:
    # The Flagsmith SDK appends its own path segments, so this is the API root with a trailing
    # slash: remote evaluation requests "flags/" beneath it.
    host = tck_backend.endpoint.host
    port = tck_backend.endpoint.port(PROXY_PORT)
    base_url = f"http://{host}:{port}/api/v1/"

    def new_provider() -> FlagsmithProvider:
        client = Flagsmith(environment_key=SERVER_SIDE_KEY, api_url=base_url)
        # use_boolean_config_value=True is required for the canonical flag set, and the reason is
        # worth recording.
        #
        # This provider defaults to resolving a boolean flag from Flagsmith's `enabled` state, with
        # feature_state_value as the opt-in. The Go and Java providers default the other way round.
        # Four providers for one product, split two-two on what a boolean flag *is* -- JavaScript
        # shares this default, Go and Java do not.
        #
        # The canonical set models booleans as values, so the default would resolve
        # boolean-zero-flag to True, which the falsy-value scenario exists to catch.
        return FlagsmithProvider(client, use_boolean_config_value=True)

    return TckConfig(
        name="flagsmith-python-remote",
        control=tck_backend.control,
        new_provider=new_provider,
        # Capability.VARIANTS is withheld: Flagsmith has no variant concept for a plain feature,
        # the evaluation response carries no variant key, and no seeding can produce one. That is
        # permitted rather than defective -- 2.2.4 makes populating the variant a SHOULD and
        # types.md marks the field optional -- so it carries no deviation entry.
        #
        # The lifecycle and event capabilities are withheld because this provider implements no
        # initialize/shutdown lifecycle the suite can assert against. Declaring them would make
        # those scenarios pass without the provider having done anything, and a vacuous pass is
        # worse than a skip.
        capabilities={
            Capability.OBJECT,
            Capability.LARGE_INTEGERS,
            Capability.TARGETING,
        },
        known_deviations=[
            KnownDeviation(
                capability=Capability.DISABLED_FLAGS,
                issue="",
                summary=(
                    "A disabled flag raises FlagsmithProviderError with error code GENERAL rather "
                    "than resolving to the caller default with no error code, so the scenario "
                    "fails with GENERAL where it expects none. Neither configuration satisfies "
                    "it: return_value_for_disabled_flags defaults to False and raises, and "
                    "setting it True returns the configured value of the flag instead of the "
                    "caller default, which the scenario also catches, because the configured "
                    "value of each disabled flag differs from the default the scenario passes in. "
                    "The Go and Java Flagsmith providers return the caller default with reason "
                    "DISABLED and no error code, which is what the tag asserts, and both declare "
                    "the capability. The JavaScript provider has the same defect as this one."
                ),
            ),
            KnownDeviation(
                capability=Capability.NUMERIC_COERCION,
                issue="",
                summary=(
                    "Withheld because of a defect rather than a design choice. Flagsmith has no "
                    "float type -- feature_state_value is natively boolean, integer or string -- "
                    "so every float is stored as a string, and _BASIC_FLAG_TYPE_MAPPINGS[FLOAT] "
                    "is a plain isinstance check against `float`. A Flagsmith float therefore "
                    "never satisfies it and get_float_details returns TYPE_MISMATCH, so reading a "
                    "float back as a float does not work at all. The Go provider handles this by "
                    "parsing the string in its Float accessor; this one does not."
                ),
            ),
        ],
        event_timeout=15.0,
        ready_timeout=30.0,
    )


scenarios(*feature_paths())
