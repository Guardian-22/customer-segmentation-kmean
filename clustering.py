from sklearn.cluster import KMeans
#import matplotlib.pyplot as plt

def find_optimal_k(X, max_k=10):
    inertias = []

    for k in range(1, max_k + 1):
        model = KMeans(n_clusters=k, random_state=69)
        model.fit(X)
        inertias.append(model.inertia_)

    return inertias


def run_kmeans(X, n_clusters):
    model = KMeans(n_clusters=n_clusters, random_state=69)
    labels = model.fit_predict(X)
    return labels, model
