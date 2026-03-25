from flask import Flask, request, Response
import os
import requests, io
import yadisk

app = Flask(__name__)
TOKEN = "0c4181a7c2cf4521964a72ff57a34a07"
y = yadisk.YaDisk(token=TOKEN)

@app.route("/")
def main_page():
    return "<p>Hello, World!</p>"

@app.route('/<path:file>')
def get_filezx(file):
    try:
        link = y.get_download_link('/' + file)
        r = requests.get(link, stream=True)
        return Response(r.iter_content(8192), status=r.status_code, headers=dict(r.headers))
    except Exception as e:
        return f"Error: {str(e)}", 500

if __name__ == "__main__":
    app.run(debug=True)
