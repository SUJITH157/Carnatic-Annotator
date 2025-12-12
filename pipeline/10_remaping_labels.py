# process_and_save.py (main loop)
from joblib import Parallel, delayed
import pandas as pd

# assume df_master loaded, song_indices computed
results = Parallel(n_jobs=N_JOBS)(delayed(process_one_song_pca)(idx) for idx in song_indices)
flat_rows = [row for song in results for row in song]
carva_df = pd.DataFrame(flat_rows)
carva_df.to_csv("carva_Mayamalavagowlai.csv", index=False)
