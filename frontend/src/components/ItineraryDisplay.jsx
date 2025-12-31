import React, { useState } from 'react';

function ItineraryDisplay({ data, onDownloadPDF }) {
  const [expandedDays, setExpandedDays] = useState({});

  const toggleDay = (optionIndex, dayIndex) => {
    const key = `${optionIndex}-${dayIndex}`;
    setExpandedDays(prev => ({
      ...prev,
      [key]: !prev[key]
    }));
  };

  const formatCurrency = (amount) => {
    return new Intl.NumberFormat('en-IN', {
      style: 'currency',
      currency: 'INR',
      minimumFractionDigits: 0
    }).format(amount);
  };

  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="text-center">
        <h2 className="text-3xl font-bold text-gray-900 mb-2">
          Your Personalized Itineraries
        </h2>
        <p className="text-gray-600 mb-4">
          Choose from these AI-generated travel plans for <strong>{data.destination}</strong>
        </p>
        <div className="flex justify-center space-x-6 text-sm text-gray-500">
          <span>📅 {data.duration} days</span>
          <span>💰 Budget: {formatCurrency(data.budget)}</span>
          <span>🎯 {data.preferences.join(', ') || 'General'}</span>
        </div>
      </div>

      {/* Itinerary Options */}
      <div className="grid gap-8">
        {data.options.map((option, optionIndex) => (
          <div key={optionIndex} className="bg-white rounded-2xl shadow-xl border border-gray-100 overflow-hidden">
            {/* Option Header */}
            <div className="bg-gradient-to-r from-blue-500 to-green-500 text-white p-6">
              <div className="flex justify-between items-start">
                <div>
                  <h3 className="text-2xl font-bold mb-2">{option.title}</h3>
                  <p className="text-blue-100 mb-4">{option.description}</p>
                  <div className="flex space-x-4 text-sm">
                    <span>💰 Total: {formatCurrency(option.total_budget)}</span>
                    <span>📍 {data.destination}</span>
                  </div>
                </div>
                <button
                  onClick={() => onDownloadPDF(optionIndex)}
                  className="bg-white text-blue-600 px-4 py-2 rounded-lg font-medium hover:bg-blue-50 transition-colors flex items-center space-x-2"
                >
                  <span>📄</span>
                  <span>Download PDF</span>
                </button>
              </div>
            </div>

            {/* Days */}
            <div className="p-6">
              <div className="space-y-4">
                {option.days.map((day, dayIndex) => (
                  <div key={dayIndex} className="border border-gray-200 rounded-lg">
                    {/* Day Header */}
                    <button
                      onClick={() => toggleDay(optionIndex, dayIndex)}
                      className="w-full p-4 text-left hover:bg-gray-50 transition-colors flex justify-between items-center"
                    >
                      <div>
                        <h4 className="font-semibold text-lg text-gray-900">
                          Day {day.day}
                        </h4>
                        <p className="text-gray-600 text-sm">
                          {day.activities.length} activities • Budget: {formatCurrency(day.total_cost)}
                        </p>
                      </div>
                      <span className="text-gray-400">
                        {expandedDays[`${optionIndex}-${dayIndex}`] ? '⏷' : '⏵'}
                      </span>
                    </button>

                    {/* Day Activities */}
                    {expandedDays[`${optionIndex}-${dayIndex}`] && (
                      <div className="border-t border-gray-200 p-4 bg-gray-50">
                        <div className="space-y-4">
                          {day.activities.map((activity, actIndex) => (
                            <div key={actIndex} className="bg-white p-4 rounded-lg shadow-sm">
                              <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                                <div>
                                  <h5 className="font-medium text-gray-900 mb-1">
                                    {activity.activity}
                                  </h5>
                                  <p className="text-sm text-gray-500">
                                    🕐 {activity.time}
                                  </p>
                                </div>
                                <div>
                                  <p className="text-sm text-gray-600">Cost</p>
                                  <p className="font-semibold text-green-600">
                                    {formatCurrency(activity.cost)}
                                  </p>
                                </div>
                                <div className="md:col-span-2">
                                  <p className="text-sm text-gray-600 mb-1">💡 Tip</p>
                                  <p className="text-sm text-gray-700">{activity.tip}</p>
                                </div>
                              </div>
                            </div>
                          ))}
                        </div>
                      </div>
                    )}
                  </div>
                ))}
              </div>

              {/* Highlights & Tips */}
              {(option.highlights?.length > 0 || option.tips?.length > 0) && (
                <div className="mt-6 grid grid-cols-1 md:grid-cols-2 gap-6">
                  {option.highlights?.length > 0 && (
                    <div className="bg-yellow-50 p-4 rounded-lg border border-yellow-200">
                      <h4 className="font-semibold text-yellow-800 mb-2">✨ Highlights</h4>
                      <ul className="space-y-1">
                        {option.highlights.map((highlight, index) => (
                          <li key={index} className="text-sm text-yellow-700">
                            • {highlight}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}

                  {option.tips?.length > 0 && (
                    <div className="bg-blue-50 p-4 rounded-lg border border-blue-200">
                      <h4 className="font-semibold text-blue-800 mb-2">💡 Travel Tips</h4>
                      <ul className="space-y-1">
                        {option.tips.map((tip, index) => (
                          <li key={index} className="text-sm text-blue-700">
                            • {tip}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                </div>
              )}
            </div>
          </div>
        ))}
      </div>

      {/* Footer */}
      <div className="text-center py-8">
        <p className="text-gray-500 text-sm">
          Generated by AI Travel Itinerary Generator • Have a wonderful trip! ✈️
        </p>
      </div>
    </div>
  );
}

export default ItineraryDisplay;