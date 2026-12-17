import sys, os, json
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "..", "..", "..", "stage2", "game"))
os.environ.setdefault("TESI_ROOT", os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "..")))
os.environ["S2_OUT"]=__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..")
from common import *
r = connect()
