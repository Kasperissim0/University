#%% import packages

import numpy as np

#%% generate some data

m = 10000

mean1 = [0, 0]
cov1 = [[1, 0.9], [0.9, 1]]
samples1 = np.random.multivariate_normal(mean1, cov1, size=m)

mean2 = [1, 1]
cov2 = [[10, -9], [-9, 10]]
samples2 = np.random.multivariate_normal(mean2, cov2, size=m)

#%% train LDA

u1 = np.mean(samples1, axis = 0)
u2 = np.mean(samples2, axis = 0)

R1 = np.cov(samples1.T)
R2 = np.cov(samples2.T)
R = (R1+R2)/2
iR = np.linalg.inv(R)

w = np.dot(u1-u2, iR)
ud = u2 - u1
b = np.dot(np.dot(ud, iR), ud.T)/2 #   (u1-u2) * iR * (u1-u2)

#%% evaluate performance of LDA
x = np.concatenate((samples1, samples2), axis = 0)
y = np.concatenate( (-np.ones(m), np.ones(m)))

yh = np.sign(np.dot(w, x.T) + b)

err = np.mean(y == yh)
print(err)

#%% plot data and classifier
plt.scatter(samples1[:, 0], samples1[:, 1])
plt.scatter(samples2[:, 0], samples2[:, 1])
plt.plot([0, w[0]], [0, w[1]])