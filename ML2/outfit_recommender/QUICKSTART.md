# Quick Start Guide - Outfit Recommendation System

## ⚡ 5-Minute Setup

### Prerequisites
- Python 3.8+ installed ([Download](https://www.python.org/downloads/))
- Internet connection (for downloading ML model on first run)
- ~500MB free disk space

---

## 🚀 Installation Steps

### Step 1: Open Command Prompt
```
Windows: Press Win + R, type "cmd", press Enter
Mac/Linux: Open Terminal
```

### Step 2: Navigate to Project Folder
```bash
cd path\to\outfit_recommender
```

### Step 3: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` prefix in terminal.

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- TensorFlow (machine learning)
- scikit-learn (similarity metrics)
- Pillow (image processing)

⏱️ **Takes 2-5 minutes** depending on internet speed.

### Step 5: (Optional) Generate Sample Images
```bash
python generate_dataset.py
```

This creates placeholder clothing images for testing.

---

## ▶️ Running the Application

### Start the Server
```bash
python app.py
```

You should see:
```
Loading MobileNetV2 model...
Model loaded successfully!
 * Running on http://127.0.0.1:5000
```

**First run warning**: MobileNetV2 downloads (~70MB). This is normal and happens only once.

### Open in Browser
Go to: **http://localhost:5000**

---

## 🎯 Using the App

1. **Upload an Image**
   - Click "Choose Image" or drag & drop
   - Select a clothing item photo (JPG, PNG, GIF)
   - Max size: 5MB

2. **Get Recommendations**
   - App analyzes the image (< 2 seconds)
   - Shows recommended pants and shoes
   - Each with a similarity score

3. **Understand the Results**
   - **90%+** = Excellent match
   - **70-90%** = Good match
   - **50-70%** = Acceptable
   - **<50%** = Different style

---

## 📁 Project Files Explained

| File | Purpose |
|------|---------|
| `app.py` | Main server (MobileNetV2, Flask API) |
| `templates/index.html` | Web interface |
| `requirements.txt` | Python dependencies |
| `generate_dataset.py` | Create sample images |
| `static/uploads/` | Saved uploaded images |
| `static/dataset/` | Clothing items database |

---

## ❌ Common Issues & Fixes

### Issue: "Module not found"
```bash
pip install --upgrade -r requirements.txt
```

### Issue: Port 5000 already in use
Edit `app.py`, change last line:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 → 5001
```

### Issue: "No recommendations"
- Ensure sample images exist: run `python generate_dataset.py`
- Or add real clothing images to `static/dataset/`

### Issue: Slow startup
- First run downloads MobileNetV2 (~70MB) - normal! ⏳
- Subsequent runs are instant

### Issue: Images not uploading
- Check file size (max 5MB)
- Ensure format is JPG, PNG, or GIF
- Check browser console (F12 → Console tab)

---

## 🔧 Customization

### Add More Clothing Items

Edit `app.py`, find `SAMPLE_DATASET` and add:

```python
'pants': [
    {'id': 'pants_1', 'name': 'Blue Jeans', 'image': 'dataset/pants_1.jpg'},
    {'id': 'pants_4', 'name': 'New Item', 'image': 'dataset/pants_4.jpg'},  # ADD THIS
]
```

### Change Number of Recommendations

In `app.py`, find:
```python
pants_recs, shoes_recs = find_recommendations(uploaded_features, top_n=3)
```

Change `3` to any number you want (e.g., `5` for 5 recommendations).

### Change Upload Port

In `app.py`, last line:
```python
app.run(debug=True, host='0.0.0.0', port=8000)  # Change 5000 to 8000
```

Then open: **http://localhost:8000**

---

## 📊 How It Works (Technical)

1. **User uploads image** → Sent to Flask server
2. **MobileNetV2 processes it** → Extracts 1280 features
3. **Compare with dataset** → Calculates similarity (cosine)
4. **Find best matches** → Returns top 3 items
5. **Display results** → Shows with scores

---

## 🚢 Deployment (Advanced)

### Using Gunicorn (Production)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Using Waitress (Windows)
```bash
pip install waitress
waitress-serve --port=5000 app:app
```

---

## 📚 Additional Resources

- **TensorFlow Docs**: https://www.tensorflow.org/
- **Flask Guide**: https://flask.palletsprojects.com/
- **scikit-learn**: https://scikit-learn.org/

---

## 🆘 Need More Help?

1. Check `README.md` for detailed documentation
2. Verify all dependencies: `pip list`
3. Check Python version: `python --version`
4. Ensure Python 3.8+

---

**That's it! You're ready to go! 🎉**

Upload a clothing image and get instant AI-powered outfit recommendations! 👗👖👟
