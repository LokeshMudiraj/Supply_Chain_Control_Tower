
import sys
from pathlib import Path

# Allow Python to find modules inside the code folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "code"))

from importlib.util import spec_from_file_location, module_from_spec


def load_module(name, filename):
    spec = spec_from_file_location(name, PROJECT_ROOT / "code" / filename)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


supplier_module = load_module(
    "supplier_risk",
    "02_supplier_risk_scoring.py"
)

inventory_module = load_module(
    "inventory_optimization",
    "03_inventory_optimization.py"
)


def test_supplier_scores():
    result = supplier_module.calculate_supplier_scores()

    assert result is not None
    assert "composite_score" in result.columns
    assert "risk_tier" in result.columns
    assert result["composite_score"].between(0, 100).all()


def test_inventory_optimization():
    result = inventory_module.optimize_inventory()

    assert result is not None
    assert "safety_stock" in result.columns
    assert "reorder_point" in result.columns
    assert "reorder_qty" in result.columns
    assert (result["reorder_qty"] >= 0).all()
