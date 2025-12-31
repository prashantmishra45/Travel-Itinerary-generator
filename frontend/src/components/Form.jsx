import React, { useState } from 'react';

const preferences = [
  { id: 'adventure', label: 'Adventure', icon: '⛰️' },
  { id: 'religious', label: 'Religious', icon: '🕉️' },
  { id: 'nature', label: 'Nature', icon: '🌿' },
  { id: 'food', label: 'Food', icon: '🍛' },
  { id: 'cultural', label: 'Cultural', icon: '🏛️' },
  { id: 'shopping', label: 'Shopping', icon: '🛍️' }
];

const popularDestinations = [
  'Delhi', 'Mumbai', 'Goa', 'Kerala', 'Rajasthan', 
  'Himachal Pradesh', 'Tamil Nadu', 'Karnataka', 'Uttarakhand'
];

function Form({ onSubmit }) {
  const [formData, setFormData] = useState({
    destination: '',
    duration: 3,
    budget: 15000,
    preferences: []
  });

  const [errors, setErrors] = useState({});
  const [showSuggestions, setShowSuggestions] = useState(false);

  const validateForm = () => {
    const newErrors = {};

    if (!formData.destination.trim()) {
      newErrors.destination = 'Destination is required';
    }

    if (formData.duration < 1 || formData.duration > 30) {
      newErrors.duration = 'Duration must be between 1 and 30 days';
    }

    if (formData.budget < 1000) {
      newErrors.budget = 'Budget must be at least ₹1,000';
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (validateForm()) {
      onSubmit(formData);
    }
  };

  const handleInputChange = (field, value) => {
    setFormData(prev => ({
      ...prev,
      [field]: value
    }));

    // Clear error when user starts typing
    if (errors[field]) {
      setErrors(prev => ({
        ...prev,
        [field]: ''
      }));
    }
  };

  const handlePreferenceToggle = (preferenceId) => {
    setFormData(prev => ({
      ...prev,
      preferences: prev.preferences.includes(preferenceId)
        ? prev.preferences.filter(p => p !== preferenceId)
        : [...prev.preferences, preferenceId]
    }));
  };

  const filteredDestinations = popularDestinations.filter(dest =>
    dest.toLowerCase().includes(formData.destination.toLowerCase())
  );

  return (
    <div className="bg-white rounded-2xl shadow-xl border border-gray-100 p-8">
      {/* Header */}
      <div className="text-center mb-8">
        <h2 className="text-3xl font-bold text-gray-900 mb-2">
          Plan Your Perfect Trip
        </h2>
        <p className="text-gray-600 max-w-2xl mx-auto">
          Tell us about your travel preferences and let our AI create amazing, 
          personalized itineraries just for you
        </p>
      </div>

      <form onSubmit={handleSubmit} className="space-y-8">
        {/* Destination Field */}
        <div className="relative">
          <label className="block text-sm font-semibold text-gray-700 mb-2">
            <span className="flex items-center">
              📍 Where would you like to go?
            </span>
          </label>
          <input
            type="text"
            value={formData.destination}
            onChange={(e) => {
              handleInputChange('destination', e.target.value);
              setShowSuggestions(e.target.value.length > 0);
            }}
            onFocus={() => setShowSuggestions(formData.destination.length > 0)}
            onBlur={() => setTimeout(() => setShowSuggestions(false), 200)}
            placeholder="Enter your dream destination..."
            className={`w-full px-4 py-3 border rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all ${
              errors.destination ? 'border-red-500' : 'border-gray-300'
            }`}
          />

          {/* Destination Suggestions */}
          {showSuggestions && filteredDestinations.length > 0 && (
            <div className="absolute z-10 w-full mt-1 bg-white border border-gray-200 rounded-lg shadow-lg max-h-48 overflow-y-auto">
              {filteredDestinations.map((dest) => (
                <button
                  key={dest}
                  type="button"
                  onClick={() => {
                    handleInputChange('destination', dest);
                    setShowSuggestions(false);
                  }}
                  className="w-full px-4 py-2 text-left hover:bg-gray-50 focus:bg-gray-50 focus:outline-none"
                >
                  {dest}
                </button>
              ))}
            </div>
          )}

          {errors.destination && (
            <p className="mt-1 text-sm text-red-600">{errors.destination}</p>
          )}
        </div>

        {/* Duration and Budget Row */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {/* Duration */}
          <div>
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              <span className="flex items-center">
                📅 How many days?
              </span>
            </label>
            <select
              value={formData.duration}
              onChange={(e) => handleInputChange('duration', parseInt(e.target.value))}
              className={`w-full px-4 py-3 border rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all ${
                errors.duration ? 'border-red-500' : 'border-gray-300'
              }`}
            >
              {Array.from({ length: 14 }, (_, i) => i + 1).map(day => (
                <option key={day} value={day}>
                  {day} {day === 1 ? 'day' : 'days'}
                </option>
              ))}
            </select>
            {errors.duration && (
              <p className="mt-1 text-sm text-red-600">{errors.duration}</p>
            )}
          </div>

          {/* Budget */}
          <div>
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              <span className="flex items-center">
                💰 What's your budget?
              </span>
            </label>
            <div className="relative">
              <span className="absolute left-3 top-3 text-gray-500">₹</span>
              <input
                type="number"
                value={formData.budget}
                onChange={(e) => handleInputChange('budget', parseInt(e.target.value) || 0)}
                placeholder="15000"
                min="1000"
                step="1000"
                className={`w-full pl-8 pr-4 py-3 border rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all ${
                  errors.budget ? 'border-red-500' : 'border-gray-300'
                }`}
              />
            </div>
            {errors.budget && (
              <p className="mt-1 text-sm text-red-600">{errors.budget}</p>
            )}
          </div>
        </div>

        {/* Preferences */}
        <div>
          <label className="block text-sm font-semibold text-gray-700 mb-4">
            <span className="flex items-center">
              ❤️ What are you interested in?
            </span>
          </label>
          <div className="grid grid-cols-2 md:grid-cols-3 gap-3">
            {preferences.map((pref) => (
              <button
                key={pref.id}
                type="button"
                onClick={() => handlePreferenceToggle(pref.id)}
                className={`p-4 border-2 rounded-lg transition-all duration-200 flex flex-col items-center space-y-2 ${
                  formData.preferences.includes(pref.id)
                    ? 'border-blue-500 bg-blue-50 text-blue-700'
                    : 'border-gray-200 hover:border-gray-300 text-gray-700'
                }`}
              >
                <span className="text-2xl">{pref.icon}</span>
                <span className="text-sm font-medium">{pref.label}</span>
              </button>
            ))}
          </div>
          <p className="mt-2 text-sm text-gray-500">
            Select all that apply (optional)
          </p>
        </div>

        {/* Submit Button */}
        <div className="pt-4">
          <button
            type="submit"
            className="w-full bg-gradient-to-r from-blue-600 to-blue-700 text-white py-4 px-8 rounded-lg font-semibold text-lg hover:from-blue-700 hover:to-blue-800 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 transition-all duration-200 shadow-lg hover:shadow-xl transform hover:-translate-y-0.5"
          >
            ✨ Generate My Itinerary
          </button>
        </div>
      </form>

      {/* Sample Data Hint */}
      <div className="mt-8 p-4 bg-gray-50 rounded-lg border">
        <p className="text-sm text-gray-600">
          <strong>💡 Try these examples:</strong> Delhi (3 days, ₹15,000) • 
          Goa (5 days, ₹25,000) • Kerala (7 days, ₹35,000)
        </p>
      </div>
    </div>
  );
}

export default Form;