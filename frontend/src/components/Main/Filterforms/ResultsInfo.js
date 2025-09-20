import React, { useState } from 'react';
import { Button, Modal } from 'antd';
import './ResultsInfo.css'
const ResultsInfo = () => {
  
  const [open, setOpen] = useState(false);
  const showModal = () => {
    setOpen(true);
  };
 
  const handleCancel = () => {
    setOpen(false);
  };
  return (
    <>
    <span className='info-icon'  onClick={showModal}>
        &#9432;
    </span>
    <div className='results-info'>
      <Modal
        open={open}
        title="What do the results show?"
        style={{fontWeight:'lighter'}}
        centered
        onCancel={handleCancel}
        footer={[
         
          
        ]}
        getContainer={false}
      >
      
         <p>This section presents the distribution and mean scores of specific 
          student groups categorized by their educational background. The test was scored on a scale from 0 to 100 points. 
          The analysis focuses on students whose only exposure to programming and computational thinking comes from elementary and secondary school. 
          </p>
          <p>Students who had completed a university-level course were excluded from these results.</p>
          <p>To preserve privacy, no data is shown if the filters apply to only a small group of students. Hence, certain subjects are not part of the filters.</p>
      
       
        
      </Modal>
      </div>
    </>
  );
};
export default ResultsInfo;