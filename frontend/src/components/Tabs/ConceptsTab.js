import React, { useState } from 'react';
import './Filter.css'; // import CSS file for styling
import RadarChart from '../charts/RadarChart';
import { Chart } from 'chart.js';

function ConceptsTab() {
  // State for chart data
  const [chartData, setChartData] = useState({
    labels: ['Concept A', 'Concept B', 'Concept C', 'Concept D', 'Concept E'], // Sample labels
    dataValues: [10, 15, 8, 12, 20], // Sample data values for radar chart
    comparisonValues: [8, 14, 10, 9, 16], // Sample comparison values
  });

  return (
    <div id="concepts" className="tab-content active">
      <div>
        <RadarChart 
          labels={chartData.labels} 
          dataValues={chartData.dataValues} 
          comparisonValues={chartData.comparisonValues} 
        />
      </div>
      <div className="filter-options">
        <label htmlFor="concept-institution">Institution:</label>
        <select id="concept-institution">
          <option value="empty">Select</option>
          <option value="institution1">UiB</option>
          <option value="institution2">UiA</option>
          <option value="institution3">UiS</option>
          <option value="institution4">NMBU</option>
          <option value="institution5">NTNU</option>
        </select>

        <label htmlFor="concept-year">Year:</label>
        <select id="concept-year">
          <option value="empty">Select</option>
          <option value="before2023">Before 2023</option>
          <option value="2023">2023</option>
          <option value="2024">2024</option>
        </select>

        <label htmlFor="concept-math">Math course:</label>
        <select id="concept-math">
          <option value="empty">Select</option>
          <option value="math-1">2P</option>
          <option value="math-2">S1</option>
          <option value="math-3">S2</option>
          <option value="math-4">R1</option>
          <option value="math-5">R2</option>
        </select>

        <label htmlFor="concept-prog">Elective course:</label>
        <select id="concept-prog">
          <option value="empty">Select</option>
          <option value="prog1">IT 1</option>
          <option value="prog2">IT 2</option>
        </select>
      </div>
    </div>
  );
}

export default ConceptsTab;
