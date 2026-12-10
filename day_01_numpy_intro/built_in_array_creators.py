# trying built-in numpy functions to make arrays
import numpy as np

np.zeros((3, 4))
np.ones((2, 3))
np.full((2, 2), 7)
np.eye(3)
np.empty((2, 2))

# sequences
np.arange(10)
np.arange(0, 20, 3)
np.linspace(0, 1, 5)
np.logspace(0, 2, 3)

# random arrays
np.random.rand(3, 3)
np.random.randn(3, 3)
np.random.randint(1, 10, size=(3, 3))
