from fastapi import FastAPI, Request
from starlette.responses import Response
# from ultralytics import YOLO
# from PIL import Image
# from io import BytesIO

app = FastAPI()

@app.get("/hello")
async def hello(request: Request):
    return Response(content="Hello world", media_type="text/plain")

"""
@app.post("/analysis")
async def analysis(request: Request):
    image_bytes = await request.body()

    model = YOLO("pillsv8n.pt")

    # You can now process image_bytes (e.g., save it, perform image processing)
    # Example: Save the image to a file (you'll need to determine the filename and extension)
    # For demonstration, let's assume it's a PNG
    # with open("uploaded_raw_image.png", "wb") as buffer:
    #     buffer.write(image_bytes)


    try:
        image_stream = BytesIO(image_bytes)
        original_image = Image.open(image_stream)

        results = model(original_image)[0]

        if (results is not None):
            # print(f"{results}")
            # print(f"{results.names}")
            # print(f"{results.boxes}")
            class_id = int(results.boxes[0].cls)
            object_name = results.names[class_id]  

            return Response(content=object_name, media_type="text/plain")
            # return Response(content="object_name", media_type="text/plain")
        else:
            return Response(content=e, media_type="text/plain")
    except Exception as e:
        return Response(content=e, media_type="text/plain")
    

    # return Response(content="Image uploaded successfully", media_type="text/plain")
"""