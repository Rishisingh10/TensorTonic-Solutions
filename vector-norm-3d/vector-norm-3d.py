import numpy as np

def vector_norm_3d(v: list) -> float | np.ndarray:
    """
    Returns a float or a NumPy array.
    """
    # Write code here
    arr=np.asarray(v,dtype=float)
    norm=np.sqrt(np.sum(arr**2,axis=-1))
    if(arr.size==1):
        return float(norm)
    else:
        return norm 


    pass