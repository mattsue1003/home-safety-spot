from scenes_a import A
try:
    from scenes_b import B
except ImportError: B=[]
SC=A+B
