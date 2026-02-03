import requests, os, base64
from flask import Flask, render_template, request
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("STABILITY_API_KEY")

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    image_base64 = None
    prompt = None

    if request.method == "POST":
        prompt = request.form.get("prompt")

        response = requests.post(
            "https://api.stability.ai/v2beta/stable-image/generate/core",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Accept": "image/*"
            },
            files={"none": ''},
            data={
                "prompt": prompt,
                "output_format": "jpeg",
                "height": 512,
                "width": 512,
                "samples": 1,
                "steps": 30
            },
        )

        if response.status_code == 200:
            image_base64 = base64.b64encode(response.content).decode("utf-8")
        else:
            print("Error:", response.text)

    return render_template(
        "index.html",
        image=image_base64,
        prompt=prompt
    )

if __name__ == "__main__":
    app.run(debug=True)


















































# import requests ,os,re

# from datetime import datetime
# from flask import Flask ,render_template ,request
# from dotenv import load_dotenv
# load_dotenv() 
# API_KEY = os.getenv("STABILITY_API_KEY")

# app = Flask(__name__)

# @app.route('/')
# def home():
#     prompt = request.args.get('prompt')
#     response = requests.post(
#     f"https://api.stability.ai/v2beta/stable-image/generate/core",
#     headers={
#         "Authorization": f"Bearer {API_KEY}",
#         "accept": "image/*"
#     },

#     files={"none": ''},
#     data={
#         "prompt": prompt ,
#         "output_format": "jpeg",
#         "height": 512,
#         "width": 512,
#         "samples": 1,
#         "steps": 30
#     },
# )
#     {
#   "image": "AAAAIGZ0eXBpc29tAAACAGlzb21pc28yYXZjMW1...",
#   "seed": 343940597,
#   "finish_reason": "SUCCESS"
# }

#     return render_template("index.html",response=response)





# if __name__ == "__main__":
#     app.run(debug=True)


# prompt =  input("Enter the text to Generate the  Image : ")

# if response.status_code == 200:
#     # 🔹 clean filename (remove special characters)
#     safe_prompt = re.sub(r'[^a-zA-Z0-9_]', '', prompt.split()[0].lower())

#     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#     filename = f"{safe_prompt}_{timestamp}.webp"

#     with open(filename, "wb") as file:
#         file.write(response.content)

#     print(f"✅ Image saved as: {filename}")
# else:
#     raise Exception(str(response.json()))