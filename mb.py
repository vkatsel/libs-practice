# import numpy as np
# import matplotlib.pyplot as plt
# from sklearn.metrics import mean_squared_error
#
# x = df["social_media_hours_daily"].values
# y = df["youth_mh_crisis_score"].values
#
# degrees = range(1, 10)
# errors = []
#
# for d in degrees:
#     coef = np.polyfit(x, y, d)
#     poly = np.poly1d(coef)
#     y_pred = poly(x)
#     mse = mean_squared_error(y, y_pred)
#     errors.append(mse)
#
# best_degree = degrees[np.argmin(errors)]
# print("Best degree:", best_degree)