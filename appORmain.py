from flask import Flask, render_template


def create_app():

    app = Flask(__name__)


    @app.route("/")
    def home():

        return render_template(
            "home.html"
        )


    return app


# Application Factory Pattern.
app = create_app() 


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )