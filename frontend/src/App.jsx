import React, { useState } from 'react';
import { ToastContainer, toast } from 'react-toastify';
import 'react-toastify/dist/ReactToastify.css';
import Form from './components/Form';
import LoadingSpinner from './components/LoadingSpinner';
import ItineraryDisplay from './components/ItineraryDisplay';
import axios from 'axios';

function App() {
  const [currentStep, setCurrentStep] = useState('form'); // 'form', 'loading', 'results'
  const [itineraryData, setItineraryData] = useState(null);
  const [formData, setFormData] = useState(null);

  // Configure axios base URL
  axios.defaults.baseURL = process.env.REACT_APP_API_URL || 'http://localhost:8080';

  const handleFormSubmit = async (data) => {
    setFormData(data);
    setCurrentStep('loading');

    try {
      const response = await axios.post('/api/generate-itinerary', data);
      setItineraryData(response.data);
      setCurrentStep('results');
      toast.success('Itinerary generated successfully!');
    } catch (error) {
      console.error('Error generating itinerary:', error);
      toast.error('Failed to generate itinerary. Please try again.');
      setCurrentStep('form');
    }
  };

  const handleBackToForm = () => {
    setCurrentStep('form');
    setItineraryData(null);
    setFormData(null);
  };

  const handleDownloadPDF = async (optionIndex) => {
    try {
      const response = await axios.post('/api/download-pdf', {
        query_id: itineraryData.query_id,
        option_index: optionIndex
      }, {
        responseType: 'blob'
      });

      // Create download link
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `itinerary_${formData.destination}_${optionIndex + 1}.pdf`);
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.URL.revokeObjectURL(url);

      toast.success('PDF downloaded successfully!');
    } catch (error) {
      console.error('Error downloading PDF:', error);
      toast.error('Failed to download PDF. Please try again.');
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-green-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center space-x-3">
              <div className="text-3xl">✈️</div>
              <div>
                <h1 className="text-xl font-bold text-gray-900">
                  AI Travel Itinerary Generator
                </h1>
                <p className="text-sm text-gray-500">
                  Create personalized travel plans powered by AI
                </p>
              </div>
            </div>
            {currentStep !== 'form' && (
              <button
                onClick={handleBackToForm}
                className="inline-flex items-center px-4 py-2 border border-gray-300 rounded-md shadow-sm text-sm font-medium text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500"
              >
                <svg className="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 19l-7-7m0 0l7-7m-7 7h18" />
                </svg>
                New Search
              </button>
            )}
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {currentStep === 'form' && (
          <div className="max-w-3xl mx-auto">
            <Form onSubmit={handleFormSubmit} />
          </div>
        )}

        {currentStep === 'loading' && (
          <div className="max-w-2xl mx-auto">
            <LoadingSpinner destination={formData?.destination} />
          </div>
        )}

        {currentStep === 'results' && itineraryData && (
          <div className="max-w-6xl mx-auto">
            <ItineraryDisplay 
              data={itineraryData} 
              onDownloadPDF={handleDownloadPDF}
            />
          </div>
        )}
      </main>

      {/* Toast Notifications */}
      <ToastContainer
        position="top-right"
        autoClose={5000}
        hideProgressBar={false}
        newestOnTop={false}
        closeOnClick
        rtl={false}
        pauseOnFocusLoss
        draggable
        pauseOnHover
        theme="light"
      />
    </div>
  );
}

export default App;