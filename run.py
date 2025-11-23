from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(
        debug=True,
        ssl_context=("localhost+2.pem", "localhost+2-key.pem"),  # your cert + key
        host="0.0.0.0",
        port=5000  # change port if needed
    )
