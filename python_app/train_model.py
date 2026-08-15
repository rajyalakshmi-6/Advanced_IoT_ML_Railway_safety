import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import ModelCheckpoint
import os

# Configuration
DATASET_DIR = "dataset"
IMG_SIZE = (224, 224)
BATCH_SIZE = 32
LEARNING_RATE = 1e-4

def train_model():
    print("Preparing data generators...")
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True,
        validation_split=0.2 
    )

    train_generator = train_datagen.flow_from_directory(
        os.path.join(DATASET_DIR, 'train'),
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='binary',
        subset='training'
    )

    validation_generator = train_datagen.flow_from_directory(
        os.path.join(DATASET_DIR, 'train'),
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='binary',
        subset='validation'
    )

    print("Building model (MobileNetV2)...")
    base_model = MobileNetV2(weights='imagenet', include_top=False, input_shape=IMG_SIZE + (3,))
    
    # Freeze base model first
    base_model.trainable = False

    x = base_model.output
    x = GlobalAveragePooling2D()(x)
    x = Dropout(0.5)(x)
    predictions = Dense(1, activation='sigmoid')(x)

    model = Model(inputs=base_model.input, outputs=predictions)

    model.compile(optimizer=Adam(learning_rate=LEARNING_RATE),
                  loss='binary_crossentropy',
                  metrics=['accuracy'])

    # Callbacks
    checkpoint = ModelCheckpoint("crack_detection_model.h5", monitor='val_accuracy', verbose=1, save_best_only=True, mode='max')

    print("Starting training (Phase 1: Frozen Base)...")
    try:
        model.fit(
            train_generator,
            steps_per_epoch=train_generator.samples // BATCH_SIZE,
            validation_data=validation_generator,
            validation_steps=validation_generator.samples // BATCH_SIZE,
            epochs=10, 
            callbacks=[checkpoint]
        )
        
        # Phase 2: Fine-Tuning
        print("Starting Fine-Tuning (Phase 2: Unfrozen Top)...")
        base_model.trainable = True
        # Fine-tune only the top layers
        for layer in base_model.layers[:-50]: 
             layer.trainable = False
             
        model.compile(optimizer=Adam(learning_rate=1e-5), # Lower LR
                      loss='binary_crossentropy',
                      metrics=['accuracy'])
                      
        model.fit(
            train_generator,
            steps_per_epoch=train_generator.samples // BATCH_SIZE,
            validation_data=validation_generator,
            validation_steps=validation_generator.samples // BATCH_SIZE,
            epochs=5, 
            callbacks=[checkpoint]
        )
        
        print("Training complete. Best model saved as 'crack_detection_model.h5'")
        
    except Exception as e:
        print(f"Error during training: {e}")
        print("Ensure you have images in dataset/train/defective and dataset/train/normal")

if __name__ == "__main__":
    if not os.path.exists(os.path.join(DATASET_DIR, 'train', 'defective')) and \
       not os.path.exists(os.path.join(DATASET_DIR, 'train', 'Defective')): # Handle case sensitivity
        print("Dataset directories missing/empty!")
    else:
        train_model()
