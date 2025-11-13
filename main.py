# main.py
import time_series_visualizer as ts
import matplotlib.pyplot as plt

# Run and show each plot
print("Generating Line Plot...")
ts.draw_line_plot()
plt.show()

print("Generating Bar Plot...")
ts.draw_bar_plot()
plt.show()

print("Generating Box Plots...")
ts.draw_box_plot()
plt.show()

print("All plots displayed successfully.")
