# Property Classification System - Comprehensive Analysis

## Executive Summary

This is a **Deep Learning-based Property Classification System** designed to automatically classify properties in Illinois as either **occupied (house)** or **vacant (land)** using multiple image sources and neural network models. The system aims to reduce property inspection costs by 70-80% by identifying only 5-10% of properties that require on-site inspection.

---

## System Purpose & Business Value

### Problem Statement
- Property inspection is expensive and time-consuming
- Manual inspection of all properties is infeasible
- Need to identify which properties require inspection vs. which don't

### Solution
- Use deep learning to classify properties from satellite/aerial imagery
- Reduce inspection workload by 70-80%
- Achieve 95% overall accuracy with 96% accuracy for land properties

---

## Architecture Overview

### 1. **Data Sources**
The system integrates multiple image types for each property:

| Image Type | Source | Update Frequency | Purpose |
|-----------|--------|------------------|---------|
| **Assessor Images** | Manual collection | 5-9 years | Property records (baseline) |
| **Aerial/Satellite** | Google Maps, Bing Maps | 6 months - 2 years | Top-down view of property |
| **Streetside** | Google Maps, Bing Maps | 6 months - 2 years | Ground-level perspective |
| **Overlaid** | Aerial + OSM building boundaries | Combined | Aerial with building highlights |

### 2. **Data Pipeline (Apache Airflow)**

```
Fetch Aerial Images
        ↓
Fetch Aerial Cropped Images (using OSM boundaries)
        ↓
Create Training/Validation/Test Batches
        ↓
Train Neural Network
        ↓
Cross-Validate Model
        ↓
Test Model Performance
        ↓
Clean Up Batches
```

**Key Statistics:**
- Training samples: 16,678 images
- Validation samples: 1,664 images
- Test samples: 1,792 images
- Class balance: Stratified sampling to handle 85.56% positive class imbalance

---

## Neural Network Models

### Model 1: **ResNet-18** (Aerial Images)
- **Input:** Satellite/aerial images from Google Maps
- **Architecture:** ResNet-18 with residual blocks
- **Processing:**
  - Extract building bounding box from OSM data
  - Crop surrounding area (128×128)
  - Zero-pad to 224×224 (ResNet standard)
  - Rotate 90° for augmentation
- **Output:** Binary classification (House/Land)
- **Performance:** High accuracy on aerial imagery

### Model 2: **ConvNet** (Overlaid Images)
- **Input:** Aerial images overlaid with OSM building boundaries
- **Architecture:** Simple convolutional network
- **Key Feature:** Building rooftops colored red for explicit attention
- **Advantage:** Learns distinction in 2-3 steps due to color coding
- **Challenge:** Depends on OSM data availability and accuracy

### Model 3: **Convolutional Autoencoder** (Assessor/Streetside Images)
- **Input:** Assessor and streetside images
- **Architecture:** Unsupervised learning with 64-dimensional encoding
- **Method:** K-means clustering (k=2) on learned embeddings
- **Rationale:** Handles label inconsistencies in old assessor images
- **Challenge:** Assessor images expensive to obtain

### Model 4: **Mixture of Experts** (Ensemble)
- **Combines:** Multiple model outputs
- **Architecture:** 
  - Expert 1 & 2 embeddings (512-dim each)
  - Concatenated (1024-dim)
  - Sigmoid gate activation
  - Final softmax layer
- **Advantage:** Leverages strengths of all image types
- **Result:** 95% overall accuracy

---

## Data Processing Pipeline

### Image Preprocessing Steps

1. **Cropping:**
   - If OSM building polygon available: crop using polygon
   - Otherwise: center crop using `image_crop_shape`

2. **Resizing:**
   - Resize to `image_resize_shape` (128×128)

3. **Augmentation:**
   - 90° rotation
   - Stratified sampling for class balance

4. **Final Output:**
   - Zero-pad or resize to `image_out_shape` (224×224×3)

### Data Quality Issues Addressed

| Issue | Solution |
|-------|----------|
| Incorrect labels | Bootstrap technique to correct labels iteratively |
| Data imbalance (85.56% positive) | Stratified sampling + balanced dataset creation |
| Spatial differences (single/multi-family, commercial) | Multiple image types capture different perspectives |
| Occluded buildings | OSM overlays provide explicit building boundaries |
| Old assessor images (5-9 years) | Autoencoder for unsupervised learning |
| Missing building boundaries | Semantic segmentation (FCN) for future enhancement |

---

## System Components

### Directory Structure

```
├── dags/                          # Apache Airflow DAGs
│   ├── train_pipeline.py         # Main training orchestration
│   └── test_pipeline.py          # Testing pipeline
│
├── jobs/                          # Job execution modules
│   ├── data_load.py              # Fetch images from APIs
│   ├── batch_create.py           # Create training batches
│   └── train_cv_test.py          # Train, validate, test
│
├── src/
│   ├── config.py                 # Configuration management
│   ├── conv_net/                 # Neural network models
│   │   ├── resnet.py            # ResNet-18 implementation
│   │   ├── convnet.py           # Simple ConvNet
│   │   ├── conv_autoencoder.py  # Autoencoder
│   │   ├── train.py             # Training logic
│   │   └── ops.py               # TensorFlow operations
│   │
│   ├── data_transformation/      # Data processing
│   │   ├── data_prep.py         # Image preprocessing
│   │   ├── data_io.py           # Data I/O operations
│   │   └── preprocessing.py     # Additional preprocessing
│   │
│   ├── external_data/            # External data collection
│   │   ├── google_aerial.py     # Google Maps API
│   │   ├── bing_aerial.py       # Bing Maps API
│   │   ├── google_streetside.py # Street view API
│   │   ├── osm_buildings.py     # OpenStreetMap data
│   │   └── zillow_api_call.py   # Zillow API integration
│   │
│   ├── semantic_segmentation/    # FCN for building detection
│   │   ├── FCN.py               # Fully Convolutional Network
│   │   └── overlay_building_bbox.py
│   │
│   └── notes/                    # Documentation
│       ├── Experiment-Record.md
│       └── metadata.md
│
├── notebooks/                     # Jupyter notebooks for analysis
│   ├── MAIN_RUN.ipynb           # Main execution notebook
│   ├── Model_eval-*.ipynb       # Model evaluation notebooks
│   ├── BootStrap-*.ipynb        # Label correction notebooks
│   └── data_loader.ipynb        # Data loading exploration
│
├── logs/                          # Airflow logs
├── airflow.cfg                    # Airflow configuration
└── README.md                      # Project documentation
```

---

## Key Technologies

| Component | Technology |
|-----------|-----------|
| **Orchestration** | Apache Airflow |
| **Deep Learning** | TensorFlow |
| **Image Processing** | OpenCV, PIL |
| **Data Handling** | NumPy, Pandas |
| **Geospatial** | GeoPandas, Shapely, OSM |
| **APIs** | Google Maps, Bing Maps, Zillow |
| **Notebooks** | Jupyter |

---

## Workflow Execution

### Airflow DAG: `PropertyClassification_training_pipeline`

**Tasks in Sequence:**

1. **fetch_aerial_images**
   - Downloads aerial images from Google/Bing Maps
   - Filters based on conditions (e.g., property type, location)

2. **fetch_aerial_cropped_images**
   - Crops images using OSM building boundaries
   - Applies preprocessing (rotation, resizing)

3. **create_aerial_cropped_batches_train_cv_test**
   - Splits data into training (80%), validation (10%), test (10%)
   - Creates stratified batches
   - Balances classes

4. **train_images**
   - Trains selected neural network
   - Optionally loads previous checkpoints
   - Saves new checkpoints
   - Writes TensorBoard summaries

5. **cross_validate_images**
   - Validates model on validation set
   - Computes metrics

6. **test_images**
   - Tests model on test set
   - Generates final performance metrics

7. **remove_batches**
   - Cleans up temporary batch files

---

## Configuration Management

### Airflow Variables
The system uses Airflow Variables for configuration:

```python
which_run              # Experiment identifier
image_type             # Type of images to use
use_checkpoint_of_run  # Previous checkpoint to load
data_filter_conditions # Conditions to filter data
use_checkpoint         # Boolean: use previous checkpoints
save_checkpoint        # Boolean: save new checkpoints
write_tensorboard_summary  # Boolean: log to TensorBoard
which_net              # Network architecture to use
batch_size             # Training batch size
proportion_cv_data     # Validation data proportion
proportion_test_data   # Test data proportion
```

---

## Model Performance

### Accuracy Metrics
- **Overall Accuracy:** 95%
- **Land Classification Accuracy:** 96%
- **House Classification Accuracy:** ~94%

### Precision-Recall Analysis
- Precision-recall curves generated for model evaluation
- Threshold optimization for business requirements

---

## Data Challenges & Solutions

### Challenge 1: Label Inconsistency
**Problem:** Assessor images are 5-9 years old; properties may have changed status
**Solution:** Bootstrap technique iteratively corrects labels using multiple image types

### Challenge 2: Class Imbalance
**Problem:** 85.56% of data is positive class (occupied)
**Solution:** Stratified sampling with balanced batch creation

### Challenge 3: Building Focus
**Problem:** Multiple buildings in image; model may focus on wrong building
**Solution:** OSM building boundaries overlaid on images for explicit attention

### Challenge 4: Image Size Trade-off
**Problem:** Small images reduce noise but lose context; large images add noise
**Solution:** Multiple image types (aerial, streetside, overlaid) provide complementary views

---

## Output & Results

### Generated Outputs

1. **Trained Models**
   - Checkpoints saved for each network type
   - Embeddings (512-dim for ResNet, 64-dim for Autoencoder)

2. **Performance Metrics**
   - Accuracy, precision, recall, F1-score
   - Confusion matrices
   - Precision-recall curves

3. **Predictions**
   - Binary classification (House/Land)
   - Probability scores from ensemble model
   - Confidence levels

4. **Logs**
   - Training logs with loss/accuracy per epoch
   - Airflow task logs
   - TensorBoard summaries

5. **Visualizations**
   - Sample predictions with images
   - Misclassification analysis
   - Feature visualizations

---

## Deployment & Usage

### Running the Pipeline

1. **Configure Airflow Variables** in Airflow UI
2. **Trigger DAG** manually or on schedule
3. **Monitor Execution** via Airflow UI
4. **Review Results** in logs and notebooks

### API Integration
- Google Maps API for aerial/streetside images
- Bing Maps API as alternative
- OpenStreetMap for building boundaries
- Zillow API for property data

---

## Future Enhancements

1. **Semantic Segmentation (FCN)**
   - Generate building boundaries from aerial images
   - Reduce dependency on OSM data

2. **Real-time Predictions**
   - REST API for single property classification
   - Batch prediction service

3. **Model Improvements**
   - Attention mechanisms for building focus
   - Transfer learning with pre-trained models
   - 3D CNN for temporal analysis

4. **Data Expansion**
   - Additional geographic regions
   - More property types (commercial, multi-family)
   - Historical data for trend analysis

---

## Summary

This is a sophisticated **end-to-end deep learning system** that:
- ✅ Automates property classification using multiple image sources
- ✅ Orchestrates complex data pipelines with Apache Airflow
- ✅ Employs ensemble learning for robust predictions
- ✅ Handles real-world data quality issues
- ✅ Achieves 95% accuracy in production
- ✅ Reduces inspection costs by 70-80%

The system demonstrates best practices in ML engineering, data processing, and production deployment.
