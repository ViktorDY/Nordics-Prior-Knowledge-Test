import React from 'react';
import './Hero.css';
import studentsImage from '../../assets/images/coding-stock-photo.jpg';

function Hero({scrollToResults, scrollToEducationInfo}) {
    return (
        <div className="header-container">
            <img src={studentsImage} alt="Sliding" className="header-image" />

            <div className="header-content">
            <h2>Nordic Prior Knowledge Test in Programming</h2>
                <div className="info-section-container">
                
                    <div className="info-section">
                    
                        <div className="info-section-title">
                            <h3>How much programming do incoming higher education students know?</h3>
                        </div>
                        <p>In the past few years, the Nordic countries have introduced programming and computational thinking into compulsory subjects throughout elementary school and high school. This can have major societal consequences as the digital competency of the general population could increase dramatically. This test explores to what extent the incoming higher education students know programming and investigates how this prior knowledge can be utilized in the teaching of computer science.</p>
                        <div>
                            <a className="readmore-button" onClick={scrollToEducationInfo}>Read more</a>
                        </div>
                    </div>
                    <div className="info-section-2">
                        <div className="results-button-section">
                            <h3>Explore the results of fall 2024</h3>
                            <p>Over 2700 students from both Norway and Sweden have taken this year's test.</p>
                            
                          
                            <a className="results-button" onClick={scrollToResults}>
                                <i className="fas fa-chart-line"></i> View Results
                            </a>

                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
}

export default Hero;
