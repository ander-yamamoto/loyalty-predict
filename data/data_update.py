#%%
import kaggle


kaggle.api.authenticate()
kaggle.api.dataset_download_files(
    "teocalvo/teomewhy-education-platform",
    path='./education-platform',
    unzip=True)
kaggle.api.dataset_download_files(
    "teocalvo/teomewhy-loyalty-system",
    path='./loyalty-system',
    unzip=True)
# %%
