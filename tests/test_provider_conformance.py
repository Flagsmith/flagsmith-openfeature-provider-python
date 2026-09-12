"""The OpenFeature Provider Conformance Suite against this provider.

The suite is Appendix F of the OpenFeature specification: the same Gherkin scenarios, against the
same canonical flag set, that every other language's provider TCK runs. See
https://github.com/open-feature/spec/issues/417.

**This module skips unless the TCK is installed.** `openfeature-provider-tck` is not on PyPI yet —
it currently lives in `open-feature/python-sdk-contrib` under `tools/openfeature-provider-tck`. So
the suite is opt-in rather than part of the default `pytest` run:

    pip install -e /path/to/python-sdk-contrib/tools/openfeature-provider-tck
    pip install testcontainers
    pytest tests/test_provider_conformance.py

It skips cleanly otherwise, so it costs the normal test run nothing.

The backend is a container: https://github.com/aepfli/flagsmith-tck-testbed — the Flagsmith Edge
Proxy with a launchpad implementing the TCK's control API in place of the Flagsmith API. The
evaluation engine under test is real; only the delivery of the environment document is synthetic.

Results at the time of writing, out of 52 scenarios: **28 passed, 5 failed, 19 skipped**. The Go,
Java and JavaScript Flagsmith providers score 31/2/19, 20/12/20 and 19/14/19 against the same
container. The failures are summarised in the pull request that added this file; two of them are
defects in this provider, and they are noted inline below.
"""

from __future__ import annotations

import os
import typing

import pytest

pytest.importorskip(
    "openfeature.contrib.tools.provider_tck",
    reason=(
        "openfeature-provider-tck is not installed. It is not published to PyPI yet; install it "
        "from open-feature/python-sdk-contrib (tools/openfeature-provider-tck) to run the "
        "conformance suite."
    ),
)
pytest.importorskip(
    "testcontainers", reason="testcontainers is required by the conformance suite"
)

from openfeature.contrib.tools.provider_tck import (  # noqa: E402
    Capability,
    HttpControl,
    KnownDeviation,
    TckConfig,
    feature_paths,
)
from pytest_bdd import scenarios  # noqa: E402
from testcontainers.core.container import DockerContainer  # noqa: E402
from testcontainers.core.waiting_utils import wait_for_logs  # noqa: E402

from flagsmith import Flagsmith  # noqa: E402

from openfeature_flagsmith.provider import FlagsmithProvider  # noqa: E402

TESTBED_IMAGE = os.environ.get(
    "FLAGSMITH_TESTBED_IMAGE", "ghcr.io/aepfli/flagsmith-tck-testbed:latest"
)

# Fixed by the testbed. The control API has no way to communicate connection parameters -- POST
# /start returns a bare 200 with no body -- so every adoption hardcodes these, exactly as a flagd
# adoption hardcodes a port.
SERVER_SIDE_KEY = "ser.provider-tck-server-key"

PROXY_PORT = 8000
CONTROL_PORT = 8080


@pytest.fixture(scope="session")
def testbed() -> typing.Iterator[DockerContainer]:
    """Start the testbed once for the whole suite and never restart it.

    Scenario isolation comes from the control API instead: the no-container-restart invariant
    exists because dynamically mapped host ports do not survive a restart.
    """
    container = DockerContainer(TESTBED_IMAGE).with_exposed_ports(
        PROXY_PORT, CONTROL_PORT
    )
    container.start()
    try:
        # The launchpad logs this once its HTTP server is up. That is readiness of the CONTROL API
        # and says nothing about the backend -- the two deliberately differ, because the control
        # API stays reachable while the backend is down during an outage scenario. The TCK calls
        # POST /start before each scenario, and /start is the operation that must not return until
        # the seeded flag state is actually being served.
        wait_for_logs(container, "launchpad listening", timeout=90)
        yield container
    finally:
        container.stop()


@pytest.fixture(scope="session")
def tck_config(testbed: DockerContainer) -> TckConfig:
    host = testbed.get_container_host_ip()
    evaluation_port = testbed.get_exposed_port(PROXY_PORT)
    control_port = testbed.get_exposed_port(CONTROL_PORT)

    # The Flagsmith SDK appends its own path segments, so this is the API root with a trailing
    # slash: remote evaluation requests "flags/" beneath it.
    base_url = f"http://{host}:{evaluation_port}/api/v1/"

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
        # The canonical set models booleans as values and seeds every flag enabled, so the default
        # would resolve boolean-zero-flag to True, which the falsy-value scenario exists to catch.
        return FlagsmithProvider(client, use_boolean_config_value=True)

    return TckConfig(
        name="flagsmith-python-remote",
        control=HttpControl(f"http://{host}:{control_port}"),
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
