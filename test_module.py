# test_module.py
import unittest
import time_series_visualizer
import matplotlib as mpl

class DataCleaningTestCase(unittest.TestCase):
    def setUp(self):
        self.df = time_series_visualizer.df

    def test_df_shape(self):
        # After cleaning, shape should match expected
        self.assertEqual(self.df.shape, (1238, 1))

    def test_df_range(self):
        # Ensure outliers were removed correctly
        low = self.df['value'].quantile(0.025)
        high = self.df['value'].quantile(0.975)
        self.assertTrue(self.df['value'].between(low, high).all())

class LinePlotTestCase(unittest.TestCase):
    def test_line_plot(self):
        fig = time_series_visualizer.draw_line_plot()
        self.assertIsInstance(fig, mpl.figure.Figure)

class BarPlotTestCase(unittest.TestCase):
    def test_bar_plot(self):
        fig = time_series_visualizer.draw_bar_plot()
        self.assertIsInstance(fig, mpl.figure.Figure)

class BoxPlotTestCase(unittest.TestCase):
    def test_box_plot(self):
        fig = time_series_visualizer.draw_box_plot()
        self.assertIsInstance(fig, mpl.figure.Figure)

if __name__ == "__main__":
    unittest.main()
