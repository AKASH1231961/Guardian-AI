import torch
from transformers import Qwen2VLForConditionalGeneration, AutoProcessor

class GuardianVLM:
    def __init__(self):
        self.model_id = "Qwen/Qwen2-VL-2B-Instruct"
        # 4-bit loading is crucial for your RTX 3050
        self.model = Qwen2VLForConditionalGeneration.from_pretrained(
            self.model_id,
            torch_dtype=torch.float16,
            device_map="auto",
            load_in_4bit=True 
        )
        self.processor = AutoProcessor.from_pretrained(self.model_id)

    def generate_report(self, image_path, event_type):
        # This will take the YOLO crop and turn it into a professional report
        prompt = f"Describe this {event_type} incident for a security report."
        # Logic for processing vision info goes here...
        return "Incident Report: Suspicious activity detected..."