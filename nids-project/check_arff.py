import sys
from scipy.io import arff
data, meta = arff.loadarff(r'D:\Programing\NDIS System\nids-project\archive\DataSets\KDDTrain+.arff')
print("Columns:")
print(meta.names())
