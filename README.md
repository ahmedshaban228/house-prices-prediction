# House Prices Prediction — Streamlit App

## Included files
- `app.py`: Streamlit user interface.
- `preprocessing.py`: reusable preprocessing transformer.
- `train_model.py`: validation, final training, and model export.
- `model_bundle.joblib`: trained model + input schema + validation metrics.
- `train.csv`: supplied training dataset.
- `validation_metrics.json`: held-out validation metrics.

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   streamlit run app.py
   ```

The app opens in your browser (usually at `http://localhost:8501`).

## Retrain the model
If `train.csv` changes, run:

```bash
python train_model.py
```

This creates/updates `model_bundle.joblib` and `validation_metrics.json`.

## Model notes
- Model: Linear Regression, matching the supplied notebook's final estimator.
- Target: `SalePrice`, trained using `log1p` and converted back using `expm1`.
- Validation: 80/20 hold-out split with `random_state=42`.
- The validation metrics are reported on the original price scale.
- The final deployed model is refitted on all available training rows after validation.

## Important
The notebook's preprocessing decisions are retained where practical, but the operations are now fitted only on the training portion and applied unchanged to validation/new input rows. This avoids fitting imputers, outlier limits, encoders, skew transforms, and scalers on validation data. `Id` and `Utilities` are excluded as in the notebook. The supplied CSV contains training data only; no unseen test dataset was supplied.
