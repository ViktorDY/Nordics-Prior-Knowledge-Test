import React from 'react';
import { Radar } from 'react-chartjs-2';
import { Chart as ChartJS, RadialLinearScale, PointElement, LineElement, Filler, Tooltip, Legend, Title } from 'chart.js';

// Register necessary components for Chart.js
ChartJS.register(RadialLinearScale, PointElement, LineElement, Filler, Tooltip, Legend, Title);

const RadarChart = ({ labels, dataValues, comparisonValues = null }) => {
    // Construct datasets dynamically
    const datasets = [
        {
            label: 'Filter1', // Label for the main dataset
            data: dataValues, // Data values for the radar chart
            fill: true,
            backgroundColor: 'rgba(75, 192, 192, 0.5)', // Background color for the area
            borderColor: 'rgba(75, 192, 192, 1)', // Border color for the area
            borderWidth: 1,
            pointBackgroundColor: 'rgba(75, 192, 192, 1)', // Color for the points
        },
    ];

    if (comparisonValues) {
        datasets.push({
            label: 'Filter2', // Label for the comparison dataset
            data: comparisonValues, // Data values for the comparison radar chart
            fill: true,
            backgroundColor: 'rgba(153, 102, 255, 0.3)', // Background color for the comparison
            borderColor: 'rgba(153, 102, 255, 1)', // Border color for the comparison
            borderWidth: 1,
            pointBackgroundColor: 'rgba(153, 102, 255, 1)', // Color for the points
        });
    }

    // Chart.js data format
    const data = {
        labels: labels, // Labels for the radar chart
        datasets: datasets, // Dynamically constructed datasets
    };

    const options = {
        plugins: {
            title: {
                display: true,
                text: 'Resultater',
                font: {
                    size: 18,
                },
                padding: {
                    top: 10,
                    bottom: 30,
                },
            },
            legend: {
                display: true, // Display the legend for datasets
                position: 'top',
            },
        },
        responsive: true,
        scales: {
            r: {
                angleLines: {
                    display: true, // Show angle lines
                },
                suggestedMin: 0, // Minimum value on the radial scale
                suggestedMax: 20,
                ticks: {
                    callback: function(value) {
                        return `${value}%`; // Add '%' to the axis values
                    },
                } // Maximum value on the radial scale
            },
        },
    };

    return (
        <div className="chart-container"> {/* Apply the chart-container class here */}
            <Radar data={data} options={options} />
        </div>
    );
};

export default RadarChart;
