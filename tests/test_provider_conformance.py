"""The OpenFeature Provider Conformance Suite (Appendix F) against this provider.

Opt-in: `openfeature-tck` is not on PyPI yet, so this skips unless it is installed from
`open-feature/python-sdk-contrib` (`tools/openfeature-tck`, with its `compose` extra)::

    pytest tests/test_provider_conformance.py

Backend and cross-language results: https://github.com/Flagsmith/flagsmith-tck-testbed

Current: 29 passed, 11 failed, 25 skipped.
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

# Fixed by the testbed, because the control API cannot hand connection parameters to a provider.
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
        # Default is False, which resolves a boolean from `enabled` rather than
        # feature_state_value -- JavaScript's default too, and the opposite of Go and Java. The
        # canonical set models booleans as values.
        return FlagsmithProvider(client, use_boolean_config_value=True)

    return TckConfig(
        name="flagsmith-python-remote",
        control=tck_backend.control,
        new_provider=new_provider,
        # Withheld, permitted rather than defective, so no deviation: VARIANTS (Flagsmith names no
        # value) and the lifecycle/event tags (no observable initialisation).
        #
        # DISABLED_FLAGS and NUMERIC_COERCION are declared and both fail: the provider attempts
        # each and gets it wrong.
        capabilities={
            Capability.OBJECT,
            Capability.LARGE_INTEGERS,
            Capability.TARGETING,
            Capability.DISABLED_FLAGS,
            Capability.NUMERIC_COERCION,
        },
        known_deviations=[
            KnownDeviation(
                capability=Capability.DISABLED_FLAGS,
                issue="",
                summary=(
                    "A disabled flag raises GENERAL rather than resolving to the caller default "
                    "with no error code. Neither configuration satisfies the scenario: "
                    "return_value_for_disabled_flags defaults to False and raises, and setting it "
                    "True returns the configured value rather than the caller default, which the "
                    "scenario also catches. Go and Java pass this; JavaScript has the same defect."
                ),
            ),
            KnownDeviation(
                capability=Capability.NUMERIC_COERCION,
                issue="",
                summary=(
                    "Flagsmith stores floats as strings, and _BASIC_FLAG_TYPE_MAPPINGS[FLOAT] is a "
                    "plain isinstance check against `float`, so a Flagsmith float never satisfies "
                    "it and get_float_details returns TYPE_MISMATCH. Reading a float back as a "
                    "float does not work at all. Go parses the stored string; this one does not."
                ),
            ),
        ],
        event_timeout=15.0,
        ready_timeout=30.0,
    )


scenarios(*feature_paths())
