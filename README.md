# 🖼️ AI Text & Image Generator (Django + OpenAI)

This project is a Django web application that allows users to generate **text** (stories, poems, code, etc.) and **AI-generated images** using OpenAI's Generative AI models.

> ⚡ **This is a Generative AI Project**  
> It uses OpenAI's GPT models (`gpt-4o-mini`) for text generation and DALL·E (`gpt-image-1`) for image generation.  
> The application takes user input (prompt) and generates brand-new, original outputs — a core capability of generative AI.

---

## 📌 Features
- **Text Generation**  
  - Powered by OpenAI’s `gpt-4o-mini` model.
  - Can generate stories, poems, articles, or code based on a user prompt.

- **Image Generation**  
  - Powered by OpenAI’s `gpt-image-1` model.
  - Supports multiple sizes: `1024x1024`, `1024x1536`, `1536x1024`, and `auto`.

- **Beautiful UI**  
  - Simple, clean HTML/CSS templates.
  - Navigation between text and image generation.

---

## 🚀 How It Works
### **Flow for Text Generation**
1. User enters a prompt in the text generator form.
2. Django view calls OpenAI API (`gpt-4o-mini`) to generate text.
3. Response is displayed back in a styled output box.

### **Flow for Image Generation**
1. User enters a description and selects size.
2. Django view calls OpenAI API (`gpt-image-1`) to generate an image.
3. The image URL is displayed on the page with download & open options.

---
