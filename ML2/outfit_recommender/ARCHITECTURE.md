# 🏗️ Outfit Recommendation System - Architecture & Data Flow

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                    OUTFIT RECOMMENDATION SYSTEM                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────────┐                                          │
│  │   USER BROWSER   │                                          │
│  │   (Frontend UI)  │                                          │
│  │                  │                                          │
│  │ - Upload Image   │                                          │
│  │ - View Results   │                                          │
│  │ - Show Scores    │                                          │
│  └────────┬─────────┘                                          │
│           │ HTTP Request/Response                             │
│           ↓                                                     │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │           FLASK WEB SERVER (app.py)                      │  │
│  ├─────────────────────────────────────────────────────────┤  │
│  │                                                           │  │
│  │  ┌──────────────────────────────────────────────────┐   │  │
│  │  │ REST API Endpoints                               │   │  │
│  │  ├──────────────────────────────────────────────────┤   │  │
│  │  │ POST /recommend                                  │   │  │
│  │  │   - Receive image file                           │   │  │
│  │  │   - Validate file                               │   │  │
│  │  │   - Extract features                            │   │  │
│  │  │   - Find recommendations                        │   │  │
│  │  │   - Return JSON results                         │   │  │
│  │  │                                                 │   │  │
│  │  │ GET /dataset-items                              │   │  │
│  │  │   - Return all available items                  │   │  │
│  │  │                                                 │   │  │
│  │  │ GET /                                           │   │  │
│  │  │   - Serve index.html page                       │   │  │
│  │  └──────────────────────────────────────────────────┘   │  │
│  │           ↓                    ↓                          │  │
│  │  ┌─────────────────┐  ┌──────────────────┐              │  │
│  │  │ IMAGE HANDLER   │  │  RECOMMENDATION  │              │  │
│  │  │                 │  │    ENGINE        │              │  │
│  │  │ - Save file     │  │                  │              │  │
│  │  │ - Validate type │  │ - Load dataset   │              │  │
│  │  │ - Check size    │  │ - Calculate sim  │              │  │
│  │  │ - Get path      │  │ - Rank results   │              │  │
│  │  │ - Error handle  │  │ - Format output  │              │  │
│  │  └─────────────────┘  └──────────────────┘              │  │
│  │           ↓                    ↓                          │  │
│  │  ┌─────────────────────────────────────────────────────┐ │  │
│  │  │      MACHINE LEARNING PIPELINE                      │ │  │
│  │  ├─────────────────────────────────────────────────────┤ │  │
│  │  │                                                    │ │  │
│  │  │  ┌──────────────────────────────────────────────┐ │ │  │
│  │  │  │ FEATURE EXTRACTION (MobileNetV2)            │ │ │  │
│  │  │  │                                              │ │ │  │
│  │  │  │ Input:  Image (JPG/PNG/GIF)                │ │ │  │
│  │  │  │         ↓                                   │ │ │  │
│  │  │  │ Resize: 224×224 pixels                      │ │ │  │
│  │  │  │         ↓                                   │ │ │  │
│  │  │  │ Norm:   Preprocess (ImageNet)               │ │ │  │
│  │  │  │         ↓                                   │ │ │  │
│  │  │  │ Model:  MobileNetV2 (Pretrained)            │ │ │  │
│  │  │  │         ↓                                   │ │ │  │
│  │  │  │ Output: 1280-D Feature Vector               │ │ │  │
│  │  │  │         [0.23, -0.45, ..., 0.78]           │ │ │  │
│  │  │  └──────────────────────────────────────────────┘ │ │  │
│  │  │                    ↓                               │ │  │
│  │  │  ┌──────────────────────────────────────────────┐ │ │  │
│  │  │  │ SIMILARITY MATCHING (Cosine)               │ │ │  │
│  │  │  │                                              │ │ │  │
│  │  │  │ Input:  Uploaded features [1280-D]         │ │ │  │
│  │  │  │         Dataset features [9 items]         │ │ │  │
│  │  │  │         ↓                                   │ │ │  │
│  │  │  │ For each dataset item:                      │ │ │  │
│  │  │  │   similarity = cosine(uploaded, dataset)    │ │ │  │
│  │  │  │   score = similarity * 100%                 │ │ │  │
│  │  │  │         ↓                                   │ │ │  │
│  │  │  │ Output: Similarity scores (0-100)           │ │ │  │
│  │  │  │         [87.3%, 71.2%, ..., 45.8%]         │ │ │  │
│  │  │  └──────────────────────────────────────────────┘ │ │  │
│  │  │                    ↓                               │ │  │
│  │  │  ┌──────────────────────────────────────────────┐ │ │  │
│  │  │  │ RANKING & SELECTION                         │ │ │  │
│  │  │  │                                              │ │ │  │
│  │  │  │ Sort by similarity (highest first)          │ │ │  │
│  │  │  │ Select top 3 pants                          │ │ │  │
│  │  │  │ Select top 3 shoes                          │ │ │  │
│  │  │  │ Format as JSON                              │ │ │  │
│  │  │  │                                              │ │ │  │
│  │  │  │ Output: {                                    │ │ │  │
│  │  │  │   "pants": [{...}, {...}, {...}],           │ │ │  │
│  │  │  │   "shoes": [{...}, {...}, {...}]            │ │ │  │
│  │  │  │ }                                            │ │ │  │
│  │  │  └──────────────────────────────────────────────┘ │ │  │
│  │  │                                                    │ │  │
│  │  └─────────────────────────────────────────────────────┘ │  │
│  │           ↓                                              │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │ DATA STORAGE                                    │   │  │
│  │  ├─────────────────────────────────────────────────┤   │  │
│  │  │                                                │   │  │
│  │  │ /static/uploads/                              │   │  │
│  │  │   └─ User uploaded images                     │   │  │
│  │  │                                                │   │  │
│  │  │ /static/dataset/                              │   │  │
│  │  │   ├─ pants_1.jpg, pants_2.jpg, ...           │   │  │
│  │  │   ├─ shoes_1.jpg, shoes_2.jpg, ...           │   │  │
│  │  │   └─ shirt_1.jpg, shirt_2.jpg, ...           │   │  │
│  │  │                                                │   │  │
│  │  │ In-memory cache:                              │   │  │
│  │  │   └─ embeddings_cache (features)              │   │  │
│  │  │                                                │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │           ↓                                              │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │ RESPONSE FORMATTER                             │   │  │
│  │  │                                                │   │  │
│  │  │ Convert to JSON:                              │   │  │
│  │  │ {                                              │   │  │
│  │  │   "success": true,                            │   │  │
│  │  │   "uploaded_image": "uploads/...",            │   │  │
│  │  │   "pants": [                                  │   │  │
│  │  │     {                                         │   │  │
│  │  │       "id": "pants_1",                        │   │  │
│  │  │       "name": "Blue Jeans",                   │   │  │
│  │  │       "similarity_score": 87.5,               │   │  │
│  │  │       "image": "dataset/pants_1.jpg"          │   │  │
│  │  │     },                                        │   │  │
│  │  │     ...                                       │   │  │
│  │  │   ],                                          │   │  │
│  │  │   "shoes": [...]                              │   │  │
│  │  │ }                                              │   │  │
│  │  │                                                │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  └─────────────────────────────────────────────────────────┘  │
│           ↑                                                     │
│           │ JSON Response                                      │
│           ↓                                                     │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │      FRONTEND JavaScript (index.html)                    │ │
│  ├──────────────────────────────────────────────────────────┤ │
│  │                                                          │ │
│  │ ┌──────────────────────────────────────────────────┐   │ │
│  │ │ RESPONSE HANDLER                                │   │ │
│  │ │                                                  │   │ │
│  │ │ Parse JSON response                            │   │ │
│  │ │ Extract pants array                            │   │ │
│  │ │ Extract shoes array                            │   │ │
│  │ │ Get image paths                                │   │ │
│  │ │ Get similarity scores                          │   │ │
│  │ └──────────────────────────────────────────────────┘   │ │
│  │                    ↓                                     │ │
│  │ ┌──────────────────────────────────────────────────┐   │ │
│  │ │ UI RENDERER                                      │   │ │
│  │ │                                                  │   │ │
│  │ │ Create recommendation cards                     │   │ │
│  │ │ Add item names                                  │   │ │
│  │ │ Add similarity scores                           │   │ │
│  │ │ Add item emojis                                 │   │ │
│  │ │ Display in grid layout                          │   │ │
│  │ │ Apply CSS styling                               │   │ │
│  │ └──────────────────────────────────────────────────┘   │ │
│  │                    ↓                                     │ │
│  │ ┌──────────────────────────────────────────────────┐   │ │
│  │ │ USER SEES                                        │   │ │
│  │ │                                                  │   │ │
│  │ │ [Uploaded Image]                                │   │ │
│  │ │                                                  │   │ │
│  │ │ 👖 RECOMMENDED PANTS                            │   │ │
│  │ │ ┌─────────┬─────────┬─────────┐               │   │ │
│  │ │ │ Item 1  │ Item 2  │ Item 3  │               │   │ │
│  │ │ │ 87% ✅  │ 71% ✓   │ 65% ◐   │               │   │ │
│  │ │ └─────────┴─────────┴─────────┘               │   │ │
│  │ │                                                  │   │ │
│  │ │ 👟 RECOMMENDED SHOES                            │   │ │
│  │ │ ┌─────────┬─────────┬─────────┐               │   │ │
│  │ │ │ Item 1  │ Item 2  │ Item 3  │               │   │ │
│  │ │ │ 92% ✅  │ 78% ✓   │ 62% ◐   │               │   │ │
│  │ │ └─────────┴─────────┴─────────┘               │   │ │
│  │ │                                                  │   │ │
│  │ └──────────────────────────────────────────────────┘   │ │
│  │                                                          │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## Data Flow Sequence Diagram

```
USER                BROWSER              SERVER              ML MODEL
 │                    │                     │                   │
 │ Upload Image        │                     │                   │
 │──────────────────────>│                    │                   │
 │                    │ POST /recommend      │                   │
 │                    │──────────────────────>│                   │
 │                    │                     │ Save File         │
 │                    │                     │ Validate          │
 │                    │                     │                   │
 │                    │                     │ Load Image        │
 │                    │                     │──────────────────>│
 │                    │                     │                   │
 │                    │                     │ Extract Features  │
 │                    │                     │<──────────────────│
 │                    │                     │                   │
 │                    │                     │ Load Dataset      │
 │                    │                     │ Extract Features  │
 │                    │                     │──────────────────>│
 │                    │                     │                   │
 │                    │                     │ Get Features      │
 │                    │                     │<──────────────────│
 │                    │                     │                   │
 │                    │                     │ Cosine Similarity │
 │                    │                     │ Calculate Scores  │
 │                    │                     │                   │
 │                    │                     │ Sort & Rank       │
 │                    │                     │ Select Top 3      │
 │                    │                     │                   │
 │                    │ JSON Response       │                   │
 │                    │<──────────────────────                   │
 │                    │                                          │
 │ See Results        │                                          │
 │<────────────────────                                          │
 │                                                               │
```

---

## Component Interaction

```
┌─────────────────────────────────────┐
│         Flask Application           │
└────┬────────────────────────────┬───┘
     │                            │
┌────▼──────────────┐    ┌─────────▼────────┐
│  Route Handlers   │    │  ML Pipeline     │
│                  │    │                  │
│ - POST /recommend├───>│ - extract_feat   │
│ - GET /          │    │ - find_recom     │
│ - GET /dataset   │    │ - cosine_sim     │
└────┬──────────────┘    └─────────┬────────┘
     │                            │
┌────▼──────────────────────┬─────▼────────────────┐
│   File System             │  TensorFlow Model    │
│                           │                      │
│ - static/uploads/         │ - MobileNetV2        │
│ - static/dataset/         │ - Keras              │
│ - templates/              │ - 1280-D Output      │
└───────────────────────────┴──────────────────────┘
```

---

## Request/Response Cycle

### Request Format (JavaScript → Server)
```javascript
// FormData with file
{
  "file": File object (JPG/PNG/GIF)
}
```

### Response Format (Server → JavaScript)
```json
{
  "success": true,
  "uploaded_image": "uploads/filename.jpg",
  "pants": [
    {
      "id": "pants_1",
      "name": "Blue Jeans",
      "image": "dataset/pants_1.jpg",
      "similarity_score": 87.5,
      "category": "pants"
    },
    {
      "id": "pants_2",
      "name": "Black Trousers",
      "image": "dataset/pants_2.jpg",
      "similarity_score": 71.2,
      "category": "pants"
    },
    {
      "id": "pants_3",
      "name": "Khaki Chinos",
      "image": "dataset/pants_3.jpg",
      "similarity_score": 65.8,
      "category": "pants"
    }
  ],
  "shoes": [
    {
      "id": "shoes_1",
      "name": "White Sneakers",
      "image": "dataset/shoes_1.jpg",
      "similarity_score": 92.1,
      "category": "shoes"
    },
    // ... more shoes
  ]
}
```

---

## ML Pipeline Details

### Image Processing Pipeline
```
Input Image (JPG/PNG)
        ↓
Load (PIL.Image)
        ↓
Resize (224×224)
        ↓
Array Conversion (numpy)
        ↓
Preprocessing (ImageNet)
        ↓
Float32 Normalization
        ↓
Add Batch Dimension
        ↓
Ready for Model
```

### Feature Extraction
```
Image Tensor (1, 224, 224, 3)
        ↓
MobileNetV2 Conv Layers
        ↓
Feature Maps
        ↓
Global Average Pooling
        ↓
1280-Dimensional Vector
        ↓
Flatten & Normalize
```

### Similarity Calculation
```
Uploaded Features: [0.23, -0.45, ..., 0.78] (1280-D)
Dataset Features:  [0.15,  0.32, ..., 0.91] (1280-D)
        ↓
Cosine Similarity = (A·B) / (||A|| × ||B||)
        ↓
Result: 0.875 (0 to 1)
        ↓
Percentage: 87.5%
```

---

## Error Handling Flow

```
Request Received
        ↓
    ┌───┴───────────────────────┐
    │ Validations               │
    ├──────────────────────────┤
    │ File exists?              │
    │    NO → Return 400 Error  │
    │    YES → Continue         │
    ├──────────────────────────┤
    │ Valid type? (JPG/PNG)     │
    │    NO → Return 400 Error  │
    │    YES → Continue         │
    ├──────────────────────────┤
    │ Size < 5MB?               │
    │    NO → Return 413 Error  │
    │    YES → Continue         │
    └───┬───────────────────────┘
        ↓
    Process Image
        ↓
    ┌───┴───────────────────────┐
    │ ML Processing             │
    ├──────────────────────────┤
    │ Extract features?         │
    │    ERROR → Return 500     │
    │    OK → Continue          │
    └───┬───────────────────────┘
        ↓
    Return Results (200 OK)
```

---

## Performance Optimization

```
┌─────────────────────────────────────┐
│  First Request (Slow)               │
├─────────────────────────────────────┤
│                                     │
│ 1. Load MobileNetV2 from disk  2s   │
│ 2. Extract features            0.5s │
│ 3. Calculate similarity        0.2s │
│                                     │
│ Total: ~2.7 seconds                 │
│                                     │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│  Subsequent Requests (Fast)         │
├─────────────────────────────────────┤
│                                     │
│ 1. Model already loaded (cached)    │
│ 2. Extract features            0.5s │
│ 3. Use cached embeddings       0.05s│
│ 4. Calculate similarity        0.1s │
│                                     │
│ Total: ~0.65 seconds                │
│                                     │
└─────────────────────────────────────┘
```

---

## Scalability Considerations

### Current Architecture
- Single Python process
- In-memory embeddings cache
- Sequential request processing
- Suitable for: ~5-10 concurrent users

### For More Users (10-100+)
```
├─ Use Gunicorn with multiple workers
├─ Add Redis for embedding cache
├─ Use background task queue
├─ Add load balancer (nginx)
└─ Deploy on cloud platform
```

---

## Summary

**This architecture provides:**
- ✅ Clean separation of concerns
- ✅ Efficient ML inference
- ✅ Fast similarity matching
- ✅ Responsive user interface
- ✅ Robust error handling
- ✅ Scalable design

**Perfect for learning or production use!** 🚀
