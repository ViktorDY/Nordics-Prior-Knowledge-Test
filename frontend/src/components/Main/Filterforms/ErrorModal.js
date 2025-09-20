import React, { useEffect, useState } from 'react';

import './ErrorModal.css'
export const MODAL_VISIBLE_MS = 2000;

/**
 * Displayed when there are too few students too show
 * @param {*} param0 
 * @returns 
 */
const ErrorModal = ({ message }) => {
    const [isVisible, setIsVisible] = useState(false);

    useEffect(() => {
        if (message) {
            setIsVisible(true);
            const timer = setTimeout(() => setIsVisible(false), MODAL_VISIBLE_MS);
            return () => clearTimeout(timer);
        }
    }, [message]);

    return (
        <div className={`modal-container ${isVisible ? 'show' : 'hide'}`}>
            {message}
        </div>
    );
};

export default ErrorModal;


