
import './Filter.css'


import React, { useState, useEffect } from 'react';

import axios from 'axios';
import {
 
  DatePicker,
  Form,
  Segmented,
} from 'antd';

const formItemLayout = {
  labelCol: {
    xs: {
      span: 24,
    },
    sm: {
      span: 6,
    },
  },
  wrapperCol: {
    xs: {
      span: 24,
    },
    sm: {
      span: 14,
    },
  },
};
const api = axios.create({
  baseURL: 'http://127.0.0.1:8000',
  headers: {
    'Content-Type': 'application/json',
  },
});
const CountryAndYearForm = ({ setYear, setCountry }) => {
  const [formCountries, setFormCountries] = useState([]);
  const [formYears, setFormYears] = useState([]);


  useEffect(() => {
    const fetchCountriesAndYears = async () => {
      try {
        const response = await api.get('/api/countries_and_years/');
        setFormCountries(response.data.test_countries);
      
        setFormYears(response.data.test_years);
        
      } catch (error) {
        console.error('Error fetching  countries and years:', error);
      }
    };

    fetchCountriesAndYears();
  }, []);

  
  


  return (
    <Form
      className="country-form custom-segmented"
      {...formItemLayout}
      
      initialValues={{
        country: 'Norway',
        years: 2024,
      }}
      style={{ maxWidth: 800 }}
    >
      <Form.Item className="country-year-filter-form" label="Country" name="country" labelCol={{ span: 15 }} >
        <Segmented
          options={formCountries}
          
          onChange={(value) => setCountry(value)}
        />
      </Form.Item>

      <Form.Item className="country-year-filter-form" label="Test year" name="years" labelCol={{ span: 15 }}>
        <Segmented
          options={formYears}
          
          onChange={(value) => setYear(value)}
        />
      </Form.Item>
    </Form>
  );
};
export default CountryAndYearForm;