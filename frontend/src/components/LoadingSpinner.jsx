import React, { useState, useEffect } from 'react';

const loadingMessages = [
  "Analyzing your preferences and finding the best experiences",
  "Searching for the perfect activities in your destination", 
  "Calculating optimal timings and budget allocations",
  "Crafting personalized recommendations just for you",
  "Almost ready! Finalizing your amazing itinerary"
];

function LoadingSpinner({ destination }) {
  const [currentMessage, setCurrentMessage] = useState(0);
  const [progress, setProgress] = useState(0);

  useEffect(() => {
    // Message rotation
    const messageInterval = setInterval(() => {
      setCurrentMessage(prev => (prev + 1) % loadingMessages.length);
    }, 1000);

    // Progress simulation
    const progressInterval = setInterval(() => {
      setProgress(prev => {
        if (prev >= 100) return 100;
        return prev + Math.random() * 15;
      });
    }, 200);

    return () => {
      clearInterval(messageInterval);
      clearInterval(progressInterval);
    };
  }, []);

  return (
    <div className="bg-white rounded-2xl shadow-xl border border-gray-100 p-8">
      {/* Header */}
      <div className="text-center mb-8">
        <div className="text-6xl mb-4 animate-bounce">🤖</div>
        <h2 className="text-3xl font-bold text-gray-900 mb-2">
          AI is Creating Your Itinerary
        </h2>
        <p className="text-gray-600">
          Generating personalized travel plans for <strong>{destination}</strong>
        </p>
      </div>

      {/* Loading Animation */}
      <div className="flex flex-col items-center space-y-6">
        {/* Spinner */}
        <div className="relative">
          <div className="w-20 h-20 border-4 border-gray-200 border-t-blue-500 rounded-full animate-spin"></div>
          <div className="absolute inset-0 flex items-center justify-center">
            <span className="text-2xl">✈️</span>
          </div>
        </div>

        {/* Progress Bar */}
        <div className="w-full max-w-md">
          <div className="bg-gray-200 rounded-full h-2">
            <div 
              className="bg-gradient-to-r from-blue-500 to-green-500 h-2 rounded-full transition-all duration-300 ease-out"
              style={{ width: `${Math.min(progress, 100)}%` }}
            ></div>
          </div>
          <p className="text-center text-sm text-gray-500 mt-2">
            {Math.round(Math.min(progress, 100))}% Complete
          </p>
        </div>

        {/* Dynamic Message */}
        <div className="text-center max-w-md">
          <p className="text-gray-700 font-medium animate-pulse">
            {loadingMessages[currentMessage]}
          </p>
        </div>

        {/* Loading Steps */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 w-full max-w-2xl mt-8">
          <div className={`p-4 rounded-lg border-2 transition-all ${
            progress > 20 ? 'border-green-500 bg-green-50' : 'border-gray-300 bg-gray-50'
          }`}>
            <div className="flex items-center space-x-2">
              <span className={`text-xl ${progress > 20 ? 'text-green-500' : 'text-gray-400'}`}>
                {progress > 20 ? '✅' : '⏳'}
              </span>
              <span className="font-medium text-sm">Preference Analysis</span>
            </div>
          </div>

          <div className={`p-4 rounded-lg border-2 transition-all ${
            progress > 60 ? 'border-green-500 bg-green-50' : 'border-gray-300 bg-gray-50'
          }`}>
            <div className="flex items-center space-x-2">
              <span className={`text-xl ${progress > 60 ? 'text-green-500' : 'text-gray-400'}`}>
                {progress > 60 ? '✅' : '⏳'}
              </span>
              <span className="font-medium text-sm">Activity Selection</span>
            </div>
          </div>

          <div className={`p-4 rounded-lg border-2 transition-all ${
            progress > 90 ? 'border-green-500 bg-green-50' : 'border-gray-300 bg-gray-50'
          }`}>
            <div className="flex items-center space-x-2">
              <span className={`text-xl ${progress > 90 ? 'text-green-500' : 'text-gray-400'}`}>
                {progress > 90 ? '✅' : '⏳'}
              </span>
              <span className="font-medium text-sm">Final Optimization</span>
            </div>
          </div>
        </div>
      </div>

      {/* Fun Facts */}
      <div className="mt-8 p-4 bg-blue-50 rounded-lg border border-blue-200">
        <p className="text-sm text-blue-800">
          <strong>💡 Did you know?</strong> Our AI considers over 500 factors including weather, 
          local events, travel times, and budget constraints to create your perfect itinerary!
        </p>
      </div>
    </div>
  );
}

export default LoadingSpinner;