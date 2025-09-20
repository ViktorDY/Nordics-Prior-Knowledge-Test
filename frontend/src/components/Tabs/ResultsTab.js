import React from 'react';
import './Filter.css';
import BarChart from '../charts/BarChart'; // Importer BarChart-komponenten

function ResultsTab() {
  // Eksempeldata for stolpediagrammet
  const labels = ['2P', 'S1', 'S2', 'R1', 'R2']; // Programmeringskonsepter
  const dataValues = [80, 90, 75, 85, 70]; // Data for første sett
  const comparisonValues = [70, 85, 80, 60, 90]; // Data for sammenligning, om ønskelig

  return (
    <div id="results" className="tab-content active">
      <div>
        <BarChart labels={labels} dataValues={dataValues} comparisonValues={comparisonValues} />
      </div>
      <div className="filter-options">
        <label htmlFor="institution">Institution:</label>
        <select id="institution">
          <option value="empty">Select</option>
          <option value="institution1">UiB</option>
          <option value="institution2">UiA</option>
          <option value="institution3">UiS</option>
          <option value="institution4">NMBU</option>
          <option value="institution5">NTNU</option>
        </select>

        <label htmlFor="year">Year:</label>
        <select id="year">
          <option value="empty">Select</option>
          <option value="before2023">Before 2023</option>
          <option value="2023">2023</option>
          <option value="2024">2024</option>
        </select>

        <label htmlFor="math-course">Math course:</label>
        <select id="math-course">
          <option value="empty">Select</option>
          <option value="math-1">2P</option>
          <option value="math-2">S1</option>
          <option value="math-3">S2</option>
          <option value="math-4">R1</option>
          <option value="math-5">R2</option>
        </select>

        <label htmlFor="progcourse">Elective courses:</label>
        <select id="progcourse">
          <option value="empty">Select</option>
          <option value="prog1">IT 1</option>
          <option value="prog2">IT 2</option>
        </select>
      </div>
    </div>
  );
}

export default ResultsTab;
