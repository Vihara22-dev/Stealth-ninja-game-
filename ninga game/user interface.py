rom urllib.parse import urlparse

def extract_features(url):
    features = []

    # Length of URL
    features.append(len(url))

    # Has IP address
    features.append(1 if re.match(r"(\d{1,3}\.){3}\d{1,3}", url) else 0)

    # Count of dots
    features.append(url.count('.'))

    # Has HTTPS
    features.append(1 if "https" in url else 0)

    # Suspicious words
    suspicious = ['login', 'secure', 'account', 'verify']
    features.append(1 if any(word in url for word in suspicious) else 0)

    # Domain length
    domain = urlparse(url).netloc
    features.append(len(domain))

    return features


