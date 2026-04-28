<!DOCTYPE html>
<html>
<head>
    <title>Phishing Detection Dashboard</title>
    <style>
        body { font-family: Arial; background: #f5f5f5; }
        .container { width: 500px; margin: auto; padding: 20px; }
        input, button { padding: 10px; width: 100%; margin-top: 10px; }
        .result { margin-top: 20px; padding: 15px; background: white; }
    </style>
</head>
<body>

<div class="container">
    <h2>Phishing URL Detection</h2>

    <form method="POST">
        <input type="text" name="url" placeholder="Enter URL..." required>
        <button type="submit">Check URL</button>
    </form>

    {% if result %}
    <div class="result">
        <p><strong>Random Forest:</strong> {{ result.rf }}</p>
        <p><strong>kNN:</strong> {{ result.knn }}</p>
        <p><strong>Final Result:</strong> {{ result.final }}</p>
    </div>
    {% endif %}
</div>

</body>
</html>