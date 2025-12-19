
import os
import uuid
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPLOADS_DIR = os.path.join(BASE_DIR, "uploads","images")


class commonService:
    @staticmethod
    async def saveImage(file):
        print("file anjkdjkjkjd",file)
        print("file",file.size/8*1024)
        file_ext = file.filename.split(".")[-1]
        filename = f"{uuid.uuid4()}.{file_ext}"
        file_path = os.path.join(UPLOADS_DIR, filename)

        # ✅ save file
        with open(file_path, "wb") as buffer:
            # print("file anjkdjkjkjd",await file.read())
            buffer.write(await file.read())

        # ✅ public URL
        file_url = f"uploads/images/{filename}"
        return file_url

CommonService = commonService()
