import pytest
import desktop.tabtearoff as mod

CASES = [
    ("tto_tab_granularity", (1,)),
    ("tto_drop_position", (1,)),
    ("tto_title_inherit", (1,)),
    ("tto_merge_index", (1,)),
    ("tto_owner_cleanup", (1,)),
    ("tto_window_identity", (1,)),
    ("load_tabtearoff", (1,)),
    ("build_tabtearoff", (1,)),
    ("render_tabtearoff", (1,)),
    ("validate_tabtearoff", (1,)),
    ("metrics_tabtearoff", (1,)),
    ("audit_tabtearoff", (1,)),
    ("fallback_tabtearoff", (1,)),
    ("determinism_tabtearoff", (1,)),
    ("replay_tabtearoff", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
