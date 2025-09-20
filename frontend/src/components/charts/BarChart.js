import React from 'react';
import { Bar,Line } from 'react-chartjs-2';
import './Chart.css'; // import css for styling
import { Chart as ChartJS, BarElement, CategoryScale, LinearScale, Tooltip, Legend, Title } from 'chart.js';

// Register necessary components for Chart.js
ChartJS.register(BarElement, CategoryScale, LinearScale,Tooltip, Legend, Title);
function adjustOpacity(rgbaColor, opacity) {
    return rgbaColor.replace(/rgba?\(([^,]+),([^,]+),([^,]+),([^)]+)\)/, (match, r, g, b, a) => {
        // Return a new rgba string with the desired opacity
        return `rgba(${r}, ${g}, ${b}, ${opacity})`;
    });
}

const BarChart = ({title,filterLabel, xAxisTitle, yAxisTitle, binCenters, bins, color, comparisonFilterLabel = null,comparisonColor = null,comparisonBins = null }) => {
    
    // Construct datasets dynamically
    const datasets = [
        {
            label: filterLabel, // Label for the first dataset
            data: bins, // Data for the first histogram
            backgroundColor: adjustOpacity(color,0.8),
            borderColor: adjustOpacity(color,1),
            
            borderWidth: 1,
          
            borderRadius: 2,
            order:2,
        
            
        }
    ];
    
    if (comparisonBins) {
        datasets.push({
            label: comparisonFilterLabel, // Label for the second dataset
            data: comparisonBins, // Data for the second histogram
            backgroundColor: adjustOpacity(comparisonColor,0.5),
            borderColor: adjustOpacity(comparisonColor, 0.8),
            borderWidth: 0.8,
            
          
            borderRadius:2,
            order:1
           
            
            
        });
    }

    // Chart.js data format
    const data = {
        labels: binCenters, // Bin centers on the x-axis
        datasets: datasets, // Dynamically constructed datasets
    };
    const options = {
        responsive: true,
        maintainAspectRatio: false, 
        plugins: {
            title: {
                display: true,
                text: title,
                font: {
                    size: 24,
                    weight: 'bold', 
                    
                },
                padding: {
                    top: 10,
                    bottom: 30,
                },
            },
            legend: {
                display: true, 
                position: 'top',

                
                labels: {
                    font: {
                        weight: 'bold',
                        
                    },
                    
                   
                   
                    
                },
                
              
               
                
        },
        tooltip: {
            callbacks: {
               
                label: function(tooltipItem) {
                    const label = tooltipItem.dataset.label;
                    const count = tooltipItem.raw;

                    return `${label} | ${yAxisTitle}: ${count}`;
                }
            },
        },
    },
        scales: {
            x: {
               


                beginAtZero:true,
                stacked: true,

                title: {
                    display: true,
                    text: xAxisTitle,
                  
                    font: {
                        size: 18,
                        weight: 'bold'
                    },
                },
                grid: {
                    
                    display: true,
                    
                },
                ticks: {
                    
                    font: {
                        size: 16,
                        
                    },
                    
                    padding: 10
                },
                
            },
            
              
            
            y: {
               // beginAtZero: true,
                title: {
                    display: true,
                    text: yAxisTitle,
                    font: {
                        size: 18,
                        weight: 'bold'
                    },
                },
                grid: {
                    display: true,
                   
                },
                ticks: {
                  
                    font: {
                        size: 16,
                    },
                    padding: 10,
                    
                }
            },
        }
    };
    

    //console.log('render chart', data);
    return (
        
            <Bar data={data} options={options} />
      
            
        
    );
};

export default BarChart;
