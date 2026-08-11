# TODO - Outfit Recommender accuracy fix

- [ ] Replace TensorFlow-random embedding logic with real embeddings using CLIP (PyTorch)
- [ ] Update `outfit_recommender/app.py` to:
  - [ ] Remove random embedding generator
  - [ ] Load CLIP model once
  - [ ] Compute embeddings for dataset images
  - [ ] Compute cosine similarity between uploaded embedding and dataset embeddings
  - [ ] Return stable similarity_score (0-100) without random boosting
- [ ] Update `outfit_recommender/requirements.txt` to add CLIP/PyTorch dependencies
- [ ] Run the server and test upload images from `static/uploads/`

