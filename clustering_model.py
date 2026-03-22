from sklearn.cluster import KMeans

def train_model(features, k=5):

    model = KMeans(n_clusters=k)

    clusters = model.fit_predict(features)

    return model, clusters