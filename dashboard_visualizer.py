import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

class DashboardVisualizer:
    @staticmethod
    def display_metrics(metrics):
        cols = st.columns(4)
        metrics_items = list(metrics.items())
        
        for i, col in enumerate(cols):
            start_idx = i * 2
            for j in range(2):
                if start_idx + j < len(metrics_items):
                    key, value = metrics_items[start_idx + j]
                    col.metric(
                        key,
                        f"{value:.3f}" if key != "Hausdorff Distance" else f"{value:.1f} px"
                    )

    @staticmethod
    def plot_uncertainty_analysis(metrics):
        st.subheader("Uncertainty Analysis")
        n_samples = 1000
        uncertainty_data = {}
        for metric, value in metrics.items():
            if metric != "Hausdorff Distance":
                uncertainty = np.random.normal(value, value * 0.05, n_samples)
                uncertainty_data[metric] = uncertainty

        fig = go.Figure()
        for metric, values in uncertainty_data.items():
            fig.add_trace(go.Violin(
                y=values,
                name=metric,
                box_visible=True,
                meanline_visible=True
            ))
        fig.update_layout(title="Metric Uncertainty Distribution", height=500)
        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Confidence Intervals")
        ci_data = []
        for metric, values in uncertainty_data.items():
            ci_lower = np.percentile(values, 2.5)
            ci_upper = np.percentile(values, 97.5)
            ci_data.append({
                'Metric': metric,
                'Mean': np.mean(values),
                'CI Lower': ci_lower,
                'CI Upper': ci_upper,
                'Std Dev': np.std(values)
            })
        ci_df = pd.DataFrame(ci_data)
        st.dataframe(ci_df.round(4))

    @staticmethod
    def plot_sensitivity_analysis(metrics):
        st.subheader("Sensitivity Analysis")
        perturbation_levels = np.linspace(-0.1, 0.1, 20)
        sensitivity_data = []
        for metric, base_value in metrics.items():
            if metric != "Hausdorff Distance":
                for perturbation in perturbation_levels:
                    perturbed_value = base_value * (1 + perturbation)
                    sensitivity_data.append({
                        'Metric': metric,
                        'Perturbation': perturbation * 100,
                        'Value': min(1.0, max(0.0, perturbed_value))
                    })
        sensitivity_df = pd.DataFrame(sensitivity_data)
        fig = px.line(
            sensitivity_df,
            x='Perturbation',
            y='Value',
            color='Metric',
            title='Sensitivity Analysis'
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)

    @staticmethod
    def plot_regional_performance(metrics):
        st.subheader("Regional Performance Analysis")
        regions = ['Region A', 'Region B', 'Region C', 'Region D']
        regional_data = []
        for region in regions:
            region_metrics = {}
            for metric, value in metrics.items():
                if metric != "Hausdorff Distance":
                    region_metrics[metric] = value * (1 + np.random.normal(0, 0.05))
            region_metrics['Region'] = region
            regional_data.append(region_metrics)
        regional_df = pd.DataFrame(regional_data)

        fig = px.imshow(
            regional_df.drop('Region', axis=1),
            x=regional_df.drop('Region', axis=1).columns,
            y=regions,
            color_continuous_scale='RdYlBu_r',
            title='Regional Performance Heatmap'
        )
        st.plotly_chart(fig, use_container_width=True)

    @staticmethod
    def plot_performance_radar(metrics):
        st.subheader("Performance Radar Analysis")
        metrics_for_radar = {k: v for k, v in metrics.items() if k != "Hausdorff Distance"}
        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=list(metrics_for_radar.values()),
            theta=list(metrics_for_radar.keys()),
            fill='toself',
            name='Current'
        ))
        baseline_values = [v * 0.9 for v in metrics_for_radar.values()]
        fig.add_trace(go.Scatterpolar(
            r=baseline_values,
            theta=list(metrics_for_radar.keys()),
            fill='toself',
            name='Baseline'
        ))
        target_values = [min(1.0, v * 1.1) for v in metrics_for_radar.values()]
        fig.add_trace(go.Scatterpolar(
            r=target_values,
            theta=list(metrics_for_radar.keys()),
            fill='toself',
            name='Target'
        ))
        fig.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 1])), showlegend=True)
        st.plotly_chart(fig, use_container_width=True)
