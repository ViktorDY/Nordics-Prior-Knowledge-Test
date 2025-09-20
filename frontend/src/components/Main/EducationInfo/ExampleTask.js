

import './ExampleTask.css'


import hljs from 'highlight.js';
import 'highlight.js/styles/monokai.css';
import '../TopicComponent.css'

import React, { useState, useEffect } from 'react';
import { Button, Modal } from 'antd';


const ExampleTask = ({ imgSrc, open, onClose }) => {
  useEffect(() => {
    if (!imgSrc) {
      onClose(); // Close the modal if imgSrc is null
    }
  }, [imgSrc, onClose]);

  return (
    <Modal
      open={open}
      centered
      onCancel={onClose}
      footer={[]}
      getContainer={false}
    >
      
        {imgSrc && <img src={imgSrc} alt="task" className="task-img" />}
      
    </Modal>
  );
};




export default ExampleTask;


