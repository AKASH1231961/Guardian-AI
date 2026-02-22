# import os
# import io
# import torch
# from fastapi import FastAPI, File, UploadFile
# from PIL import Image
# from transformers import Qwen2VLForConditionalGeneration, AutoProcessor, BitsAndBytesConfig # Added BitsAndBytesConfig
# from qwen_vl_utils import process_vision_info
# import uvicorn 

# # 1. Initialize FastAPI
# app = FastAPI()

# # Make sure the memory folder exists
# if not os.path.exists("memory"):
#     os.makedirs("memory")

# # 2. LOAD THE BRAIN (Optimized for 4GB VRAM)
# print("Loading Local Qwen2-VL to GPU...")
# MODEL_ID = "Qwen/Qwen2-VL-2B-Instruct"

# # We use BitsAndBytesConfig to properly handle 4-bit loading
# bnb_config = BitsAndBytesConfig(
#     load_in_4bit=True,
#     bnb_4bit_use_double_quant=True,
#     bnb_4bit_quant_type="nf4",
#     bnb_4bit_compute_dtype=torch.float16
# )

# model = Qwen2VLForConditionalGeneration.from_pretrained(
#     MODEL_ID,
#     quantization_config=bnb_config, # Use the config instead of direct kwarg
#     device_map="auto"
# )
# processor = AutoProcessor.from_pretrained(MODEL_ID)

# @app.post("/analyze-crash")
# async def analyze_crash(file: UploadFile = File(...)):
#     # 3. Receive and save the image
#     image_data = await file.read()
#     file_path = f"memory/{file.filename}"
    
#     with open(file_path, "wb") as f:
#         f.write(image_data)

#     # 4. Process for Local VLM
#     # 4. Process for Local VLM
#     # messages = [
#     #     {
#     #         "role": "user",
#     #         "content": [
#     #             {"type": "image", "image": file_path},
#     #            {"type": "text", "text": "Analyze this traffic camera frame. 1. Confirm if a collision occurred. 2. Estimate severity (Low, Medium, High). 3. Suggest immediate action. Format as a concise summary."},
#     #         ],
#     #     }
#     # ]
# # Update the 'messages' section inside analyze_crash:
#     messages = [
#     {
#     "role": "user",
#     "content": [
#         {"type": "image", "image": file_path},
#         {
#             "type": "text", 
#             "text": (
#                 "Look at this traffic incident. If there is a crash, describe exactly what "
#                 "is happening between the vehicles in one descriptive sentence. "
#                 "Do not use brackets like [COLLISION] and do not use bullet points. "
#                 "If it is just cars passing each other, simply say IGNORE."
#                     )
#         },
#     ],
#     }
#     ]
#     # Prepare inputs using the processor and chat template
#     text = processor.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
#     image_inputs, video_inputs = process_vision_info(messages)
#     inputs = processor(
#         text=[text],
#         images=image_inputs,
#         videos=video_inputs,
#         padding=True,
#         return_tensors="pt",
#     ).to("cuda")

#     # 5. Generate Inference
#     generated_ids = model.generate(**inputs, max_new_tokens=128)
#     generated_ids_trimmed = [
#         out_ids[len(in_ids) :] for in_ids, out_ids in zip(inputs.input_ids, generated_ids)
#     ]
#     analysis_text = processor.batch_decode(
#         generated_ids_trimmed, skip_special_tokens=True, clean_up_tokenization_spaces=False
#     )[0]

#     print(f"--- LOCAL INCIDENT REPORT ---\n{analysis_text}\n---------------------------")

#     return {
#         "status": "Success",
#         "analysis": analysis_text,
#         "saved_at": file_path,
#         "hardware": "RTX 3050 (4-bit Local)"
#     }

# if __name__ == "__main__":
#     uvicorn.run(app, host="0.0.0.0", port=8000)


import os
import io
import torch
import random
from fastapi import FastAPI, File, UploadFile
from PIL import Image
from transformers import Qwen2VLForConditionalGeneration, AutoProcessor, BitsAndBytesConfig
from qwen_vl_utils import process_vision_info
import uvicorn 

app = FastAPI()

# Create necessary folders
for folder in ["memory", "golden_piece", "reject_piece"]:
    if not os.path.exists(folder):
        os.makedirs(folder)

# --- MODEL LOADING (4-bit Optimized) ---
MODEL_ID = "Qwen/Qwen2-VL-2B-Instruct"
bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_use_double_quant=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.float16
)

model = Qwen2VLForConditionalGeneration.from_pretrained(
    MODEL_ID,
    quantization_config=bnb_config,
    device_map="auto"
)
processor = AutoProcessor.from_pretrained(MODEL_ID)

def get_random_example(folder_path):
    """Helper to pick a visual example for few-shotting"""
    if os.path.exists(folder_path):
        files = [f for f in os.listdir(folder_path) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        if files:
            return os.path.join(folder_path, random.choice(files))
    return None

@app.post("/analyze-crash")
async def analyze_crash(file: UploadFile = File(...)):
    # 1. Save incoming incident
    image_data = await file.read()
    file_path = f"memory/{file.filename}"
    with open(file_path, "wb") as f:
        f.write(image_data)

    # 2. Fetch Few-Shot Examples
    golden_example = get_random_example("golden_piece")
    reject_example = get_random_example("reject_piece")

    # 3. Build Multi-Image Message
    content = []
    
    if golden_example:
        content.append({"type": "image", "image": golden_example})
        content.append({"type": "text", "text": " This is a real accident with clear vehicle impact."})
    
    if reject_example:
        content.append({"type": "image", "image": reject_example})
        content.append({"type": "text", "text": "The image above is a REJECT PIECE: This is NOT a crash. It is just cars passing or stopping safely."})

    # Add the current image to analyze
    content.append({"type": "image", "image": file_path})
    content.append({
        "type": "text", 
        "text": (
            "Analyze this final image using the examples provided. "
            "If it matches the GOLDEN PIECE, describe the crash in two sentence. "
            "If it matches the REJECT PIECE or shows no damage, say only 'IGNORE'."
        )
    })

    messages = [{"role": "user", "content": content}]

    # 4. Inference Logic
    text = processor.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    image_inputs, video_inputs = process_vision_info(messages)
    
    inputs = processor(
        text=[text],
        images=image_inputs,
        videos=video_inputs,
        padding=True,
        return_tensors="pt",
    ).to("cuda")

    # Limit max tokens to keep it fast
    generated_ids = model.generate(**inputs, max_new_tokens=64)
    generated_ids_trimmed = [
        out_ids[len(in_ids) :] for in_ids, out_ids in zip(inputs.input_ids, generated_ids)
    ]
    analysis_text = processor.batch_decode(
        generated_ids_trimmed, skip_special_tokens=True, clean_up_tokenization_spaces=False
    )[0]

    print(f"--- FEW-SHOT REPORT ---\n{analysis_text}\n-----------------------")

    return {
        "status": "Success",
        "analysis": analysis_text,
        "saved_at": file_path,
        "shot_info": {"golden": bool(golden_example), "reject": bool(reject_example)}
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)