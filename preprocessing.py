import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.preprocessing import OneHotEncoder, StandardScaler

class HousePreprocessor(BaseEstimator, TransformerMixin):
    """Reproducible preprocessing based on the supplied house_prices notebook."""
    NONE_COLS = ['MasVnrType','Alley','BsmtQual','BsmtCond','BsmtExposure','BsmtFinType1','BsmtFinType2','FireplaceQu','GarageType','GarageFinish','GarageQual','GarageCond','PoolQC','Fence','MiscFeature','Exterior1st','Exterior2nd']
    ZERO_COLS = ['GarageYrBlt','MasVnrArea','GarageCars','GarageArea']
    MEDIAN_COLS = ['LotFrontage','BsmtFinSF1','BsmtFinSF2','BsmtUnfSF','TotalBsmtSF','BsmtFullBath','BsmtHalfBath']
    MODE_COLS = ['MSZoning','Functional','Electrical','KitchenQual','SaleType']
    CONTINUOUS_COLS = ['1stFlrSF','LotFrontage','LotArea','YearBuilt','YearRemodAdd','MasVnrArea','BsmtFinSF1','BsmtFinSF2','BsmtUnfSF','TotalBsmtSF','2ndFlrSF','LowQualFinSF','GrLivArea','GarageYrBlt','GarageArea','WoodDeckSF','OpenPorchSF','EnclosedPorch','3SsnPorch','ScreenPorch','PoolArea','MiscVal']
    OUTLIER_SKIP = ['MiscVal','PoolArea','ScreenPorch','3SsnPorch','EnclosedPorch','BsmtHalfBath','BsmtFinSF2','LowQualFinSF','KitchenAbvGr']

    def _clean_columns(self, X):
        X = X.copy()
        return X.drop(columns=['Id', 'Utilities'], errors='ignore')

    def fit(self, X, y=None):
        X = self._clean_columns(X)
        self.columns_ = X.columns.tolist()
        self.numeric_cols_ = X.select_dtypes(include=[np.number]).columns.tolist()
        self.categorical_cols_ = [c for c in X.columns if c not in self.numeric_cols_]

        self.numeric_fill_ = {}
        for col in self.numeric_cols_:
            if col in self.ZERO_COLS:
                self.numeric_fill_[col] = 0
            else:
                self.numeric_fill_[col] = X[col].median()

        self.category_fill_ = {}
        for col in self.categorical_cols_:
            if col in self.NONE_COLS:
                self.category_fill_[col] = 'None'
            else:
                modes = X[col].mode(dropna=True)
                self.category_fill_[col] = modes.iloc[0] if len(modes) else 'Unknown'

        X = self._impute(X)
        self.outlier_bounds_ = {}
        for col in self.numeric_cols_:
            if col not in self.OUTLIER_SKIP:
                q1, q3 = X[col].quantile([0.25, 0.75])
                iqr = q3 - q1
                self.outlier_bounds_[col] = (q1 - 1.5 * iqr, q3 + 1.5 * iqr)
        X = self._cap(X)

        self.log_positive_ = []
        self.log_negative_ = []
        self.negative_max_ = {}
        for col in self.CONTINUOUS_COLS:
            if col in X.columns and col in self.numeric_cols_:
                skew = X[col].skew()
                if skew >= 1:
                    self.log_positive_.append(col)
                elif skew <= -1:
                    self.log_negative_.append(col)
                    self.negative_max_[col] = X[col].max()

        X = self._transform_skew(X)
        self.scaler_cols_ = [c for c in self.CONTINUOUS_COLS if c in X.columns and c in self.numeric_cols_]
        self.scaler_ = StandardScaler()
        if self.scaler_cols_:
            self.scaler_.fit(X[self.scaler_cols_])

        self.encoder_ = OneHotEncoder(
            sparse_output=False, drop='first', handle_unknown='ignore'
        )
        if self.categorical_cols_:
            self.encoder_.fit(X[self.categorical_cols_])
        return self

    def _impute(self, X):
        X = X.copy()
        for col, value in self.numeric_fill_.items():
            X[col] = X[col].fillna(value)
        for col, value in self.category_fill_.items():
            X[col] = X[col].fillna(value).astype(str)
        return X

    def _cap(self, X):
        X = X.copy()
        for col, (low, high) in self.outlier_bounds_.items():
            X[col] = X[col].clip(lower=low, upper=high)
        return X

    def _transform_skew(self, X):
        X = X.copy()
        for col in self.log_positive_:
            X[col] = np.log1p(X[col].clip(lower=0))
        for col in self.log_negative_:
            X[col] = np.log1p((self.negative_max_[col] - X[col]).clip(lower=0))
        return X

    def transform(self, X):
        X = self._clean_columns(X)
        # Align columns to the training schema; ignore unexpected columns.
        X = X.reindex(columns=self.columns_)
        X = self._impute(X)
        X = self._cap(X)
        X = self._transform_skew(X)

        numeric = X[self.numeric_cols_].astype(float).copy()
        if self.scaler_cols_:
            numeric.loc[:, self.scaler_cols_] = self.scaler_.transform(X[self.scaler_cols_])
        if self.categorical_cols_:
            encoded = self.encoder_.transform(X[self.categorical_cols_])
            encoded_df = pd.DataFrame(
                encoded,
                columns=self.encoder_.get_feature_names_out(self.categorical_cols_),
                index=X.index
            )
            numeric = pd.concat([numeric, encoded_df], axis=1)
        return numeric

    def get_feature_names_out(self, input_features=None):
        names = list(self.numeric_cols_)
        if self.categorical_cols_:
            names += list(self.encoder_.get_feature_names_out(self.categorical_cols_))
        return np.asarray(names, dtype=object)
