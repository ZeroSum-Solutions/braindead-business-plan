import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from zs_aeo.brand import load_brand  # noqa: E402

BRAND = load_brand(os.path.join(os.path.dirname(HERE), "configs", "zerosumsolutions.json"))
