import React, { useRef } from 'react';
import Hero from './components/header/Hero';
import Main from './components/Main/Main';
import Footer from './components/footer/Footer';
import './App.css';
import NavBar from './components/header/NavBar';
import './components/header/NavBar.css';

function App() {
  const resultsRef = useRef(null);
  const readMoreRef = useRef(null);
  const educationInfoRef = useRef(null);
  const reportsAndApplyRef = useRef(null);

  // Scroll to top
  const scrollToTop = () => {
    window.scrollTo({
      top: 0,
      behavior: 'smooth',
    });
  };

  // Scroll result
  const scrollToResults = () => {
    window.scrollTo({
      top: resultsRef.current.offsetTop - 200,
      behavior: 'smooth',
    });
  };

  // Scroll to test topics
  const scrollToReadMore = () => {
    window.scrollTo({
      top: readMoreRef.current.offsetTop - 80,
      behavior: 'smooth',
    });
  };

  // Scroll to education information
  const scrollToEducationInfo = () => {
    const targetPosition = educationInfoRef.current.getBoundingClientRect().top + window.scrollY;
    window.scrollTo({
      top: targetPosition - 140,
      behavior: 'smooth',
    });
  };

  // Scroll to Reports and Apply section
  const scrollToReportsAndApply = () => {
    window.scrollTo({
      top: reportsAndApplyRef.current.offsetTop - 80,
      behavior: 'smooth',
    });
  };

  return (
    <div className="App">
      <NavBar 
        scrollToTop={scrollToTop}
        scrollToResults={scrollToResults} 
        scrollToReadMore={scrollToReadMore} 
        scrollToEducationInfo={scrollToEducationInfo}
        scrollToReportsAndApply={scrollToReportsAndApply}
      />
      <Hero 
        scrollToResults={scrollToResults} 
        scrollToEducationInfo={scrollToEducationInfo}
      />
      <Main 
        readMoreRef={readMoreRef} 
        resultsRef={resultsRef} 
        educationInfoRef={educationInfoRef}
        reportsAndApplyRef={reportsAndApplyRef}
      />
      <div ref={reportsAndApplyRef}>
        <Footer/>
      </div>
      
     
    </div>
  );
}

export default App;
