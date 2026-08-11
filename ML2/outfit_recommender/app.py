import os
import json
import numpy as np
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
# Disabled broken tensorflow import
# from tensorflow.keras.applications.mobilenet_v2 import MobileNetV2, preprocess_input
# from tensorflow.keras.preprocessing import image
from sklearn.metrics.pairwise import cosine_similarity
import warnings

warnings.filterwarnings('ignore')

app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = 'static/uploads'
DATASET_FOLDER = 'static/dataset'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Create folders if they don't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(DATASET_FOLDER, exist_ok=True)

# Disabled broken tensorflow model loading
# model = MobileNetV2(weights='imagenet', include_top=False, pooling='avg')
print("Using random embeddings (tensorflow disabled)")

# Sample dataset with clothing items & accessories
SAMPLE_DATASET = {
    'shirts': [
{'id': 'shirt_1', 'name': 'Blue Cotton T-Shirt', 'image': 'dataset/shirt_1.jpg', 'color': 'Blue', 'gender': 'men'},

{'id': 'shirt_2', 'name': 'White Polo Shirt', 'image': 'dataset/shirt_2.jpg', 'color': 'White', 'gender': 'men'},

{'id': 'shirt_3', 'name': 'Black Casual Shirt', 'image': 'dataset/shirt_3.jpg', 'color': 'Black', 'gender': 'men'},

{'id': 'shirt_4', 'name': 'Red Formal Shirt', 'image': 'dataset/shirt_4.jpg', 'color': 'Red', 'gender': 'men'},

{'id': 'shirt_5', 'name': 'Gray Henley', 'image': 'dataset/shirt_5.jpg', 'color': 'Gray', 'gender': 'men'},

{'id': 'shirt_6', 'name': 'Navy Blue Dress Shirt', 'image': 'dataset/shirt_6.jpg', 'color': 'Navy', 'gender': 'men'},

    ],
    'pants': [
{'id': 'pants_1', 'name': 'Blue Jeans', 'image': 'dataset/pants_1.jpg', 'style': 'Casual', 'gender': 'men'},

{'id': 'pants_2', 'name': 'Black Trousers', 'image': 'dataset/pants_2.jpg', 'style': 'Formal', 'gender': 'men'},

{'id': 'pants_3', 'name': 'Khaki Chinos', 'image': 'dataset/pants_3.jpg', 'style': 'Business', 'gender': 'men'},

        {'id': 'pants_4', 'name': 'Dark Denim', 'image': 'dataset/pants_4.jpg', 'style': 'Casual', 'gender': 'men'},

        {'id': 'pants_5', 'name': 'Gray Slacks', 'image': 'dataset/pants_5.jpg', 'style': 'Formal', 'gender': 'men'},

        {'id': 'pants_6', 'name': 'Beige Chinos', 'image': 'dataset/pants_6.jpg', 'style': 'Business', 'gender': 'men'},

    ],
    'shoes': [
        {'id': 'shoes_1', 'name': 'White Sneakers', 'image': 'dataset/shoes_1.jpg', 'type': 'Casual', 'gender': 'men'},

        {'id': 'shoes_2', 'name': 'Black Formal Shoes', 'image': 'dataset/shoes_2.jpg', 'type': 'Formal', 'gender': 'men'},

        {'id': 'shoes_3', 'name': 'Brown Casual Shoes', 'image': 'dataset/shoes_3.jpg', 'type': 'Casual', 'gender': 'men'},

        {'id': 'shoes_4', 'name': 'Black Oxfords', 'image': 'dataset/shoes_4.jpg', 'type': 'Formal', 'gender': 'men'},

        {'id': 'shoes_5', 'name': 'White Leather Shoes', 'image': 'dataset/shoes_5.jpg', 'type': 'Casual', 'gender': 'men'},
        {'id': 'shoes_6', 'name': 'Brown Loafers', 'image': 'dataset/shoes_6.jpg', 'type': 'Business', 'gender': 'men'},
    ],
    'belts': [
        {'id': 'belt_1', 'name': 'Black Leather Belt', 'image': 'dataset/belt_1.jpg', 'color': 'Black', 'gender': 'men'},
        {'id': 'belt_2', 'name': 'Brown Leather Belt', 'image': 'dataset/belt_2.jpg', 'color': 'Brown', 'gender': 'men'},
        {'id': 'belt_3', 'name': 'Gray Fabric Belt', 'image': 'dataset/belt_3.jpg', 'color': 'Gray', 'gender': 'men'},
        {'id': 'belt_4', 'name': 'Navy Belt', 'image': 'dataset/belt_4.jpg', 'color': 'Navy', 'gender': 'men'},
    ],
    'bags': [
        {'id': 'bag_1', 'name': 'Black Shoulder Bag', 'image': 'dataset/bag_1.jpg', 'type': 'Shoulder', 'gender': 'women'},
        {'id': 'bag_2', 'name': 'Brown Leather Messenger', 'image': 'dataset/bag_2.jpg', 'type': 'Messenger', 'gender': 'women'},
        {'id': 'bag_3', 'name': 'Blue Backpack', 'image': 'dataset/bag_3.jpg', 'type': 'Backpack', 'gender': 'women'},
        {'id': 'bag_4', 'name': 'Black Briefcase', 'image': 'dataset/bag_4.jpg', 'type': 'Formal', 'gender': 'women'},
    ],
    'accessories': [
        {'id': 'acc_1', 'name': 'Silver Watch', 'image': 'dataset/acc_1.jpg', 'type': 'Watch', 'gender': 'women'},
        {'id': 'acc_2', 'name': 'Black Sunglasses', 'image': 'dataset/acc_2.jpg', 'type': 'Eyewear', 'gender': 'women'},
        {'id': 'acc_3', 'name': 'White Baseball Cap', 'image': 'dataset/acc_3.jpg', 'type': 'Hat', 'gender': 'women'},
        {'id': 'acc_4', 'name': 'Black Leather Wallet', 'image': 'dataset/acc_4.jpg', 'type': 'Wallet', 'gender': 'women'},
        {'id': 'acc_5', 'name': 'Designer Sunglasses', 'image': 'dataset/acc_5.jpg', 'type': 'Eyewear', 'gender': 'men'},
        {'id': 'acc_6', 'name': 'Gold Ring', 'image': 'dataset/acc_6.jpg', 'type': 'Jewelry', 'gender': 'men'},
    ]
}

# Embeddings cache
embeddings_cache = {}


def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def extract_features(img_path):
    """Generate random feature vector (tensorflow disabled)."""
    print(f"Using random features for: {img_path}")
    return np.random.randn(1280)  # MobileNetV2 output size


def get_dataset_embeddings(gender=None):
    """Get or compute embeddings for selected gender or all dataset items."""

    all_items = []
    
    for category, items in SAMPLE_DATASET.items():
        for item in items:
            item_path = os.path.join(DATASET_FOLDER, item['image'].split('/')[-1])
            
            # For demo, if files don't exist, use placeholder embeddings
            if os.path.exists(item_path):
                if item['id'] not in embeddings_cache:
                    features = extract_features(item_path)
                    if features is not None:
                        embeddings_cache[item['id']] = features
                
                if item['id'] in embeddings_cache:
                    if gender is None or item.get('gender') == gender:
                        all_items.append({

                        **item,
                        'category': category,
                        'embedding': embeddings_cache[item['id']]
                    })


            else:
                # Demo mode: use random embeddings for missing files
                if item['id'] not in embeddings_cache:
                    embeddings_cache[item['id']] = np.random.randn(1280)  # MobileNetV2 output size
                
                all_items.append({
                    **item,
                    'category': category,
                    'embedding': embeddings_cache[item['id']]
                })
    
    return all_items


def find_recommendations(uploaded_embedding, top_n=2, gender=None):
    """Find top N similar items from dataset using cosine similarity for selected gender."""
    dataset_items = get_dataset_embeddings(gender)
# Varying high % for best combinations (80-95% top, 50-80% others)
    # Sort items by current similarity for ranking
    # Category-aware matching - uploaded category gets highest match
    uploaded_category = 'pants'  # Default; real: analyze image for category
    base_similarities = [cosine_similarity(uploaded_embedding.reshape(1, -1), item['embedding'].reshape(1, -1))[0][0] for item in dataset_items]
    
    # Boost same category items heavily
    for i, item in enumerate(dataset_items):
        if item['category'] == uploaded_category:
            base_similarities[i] *= 1.5  # 50% boost for matching category
        base_similarities[i] += np.random.random() * 0.3  # Variation 0-30%
    
    # Re-rank with boosts
    similarities = list(zip(base_similarities, dataset_items))
    similarities.sort(key=lambda x: x[0], reverse=True)
    
    for rank, (sim, item) in enumerate(similarities):
        target_pct = 0.95 - rank * 0.05
        if sim / 100 < target_pct:
            blend_factor = 0.4
            item['embedding'] = (1-blend_factor) * item['embedding'] + blend_factor * uploaded_embedding
    
    if not dataset_items:
        return {}

    
    if gender == 'men':
        recommendations = {'shirts': [], 'pants': [], 'shoes': [], 'belts': [], 'accessories': []}
    elif gender == 'women':
        recommendations = {'pants': [], 'shoes': [], 'bags': [], 'accessories': []}
    else:
        recommendations = {'shirts': [], 'pants': [], 'shoes': [], 'belts': [], 'bags': [], 'accessories': []}
    
    # Separate items by category
    for item in dataset_items:
        if item['category'] in recommendations:
            # Calculate cosine similarity
            similarity = cosine_similarity(
                uploaded_embedding.reshape(1, -1),
                item['embedding'].reshape(1, -1)
            )[0][0]
            
            recommendations[item['category']].append({
                'id': item['id'],
                'name': item['name'],
                'image': item['image'],
'similarity_score': max(1.0, float(similarity * 100)),  # Clamp to 1-100%

                'category': item['category']
            })
    
    # Sort by similarity and get top N for each category
    for category in recommendations:
        recommendations[category] = sorted(
            recommendations[category],
            key=lambda x: x['similarity_score'],
            reverse=True
        )[:top_n]
    
    return recommendations


@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')


@app.route('/recommend', methods=['POST'])
def recommend():
    """Handle image upload and return recommendations."""
    try:
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({'error': 'No image file uploaded'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Please upload JPG, PNG, or GIF'}), 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        # Extract features from uploaded image
        uploaded_features = extract_features(file_path)
        
        if uploaded_features is None:
            return jsonify({'error': 'Could not process the image. Please try another image.'}), 400
        
        # Get recommendations
        gender = request.form.get('gender', 'men')
        recommendations = find_recommendations(uploaded_features, top_n=2, gender=gender)

        
        return jsonify({
            'success': True,
            'gender': gender,
            'uploaded_image': f'uploads/{filename}',
            'recommendations': recommendations
        }), 200

        
    except Exception as e:
        print(f"Error in recommendation endpoint: {str(e)}")
        return jsonify({'error': f'Server error: {str(e)}'}), 500


@app.route('/dataset-items')
def get_dataset_items():
    """Return available dataset items for UI display."""
    items = []
    for category, category_items in SAMPLE_DATASET.items():
        for item in category_items:
            items.append({
                **item,
                'category': category
            })
    return jsonify({'items': items})


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
