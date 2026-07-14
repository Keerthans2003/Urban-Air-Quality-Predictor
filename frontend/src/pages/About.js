import React from 'react';

const About = () => {
  return (
    <div className="space-y-8">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-gray-900 dark:text-white">
          About Urban Air Quality Predictor
        </h1>
        <p className="text-gray-600 dark:text-gray-300 mt-1">
          Understanding air quality and its impact on health
        </p>
      </div>

      {/* What is AQI */}
      <div className="card">
        <h2 className="text-xl font-semibold text-gray-900 dark:text-white mb-4">
          What is Air Quality Index (AQI)?
        </h2>
        <div className="space-y-4 text-gray-600 dark:text-gray-300">
          <p>
            The Air Quality Index (AQI) is a standardized indicator used to communicate how clean or polluted the air is,
            and what associated health effects might be of concern for the public. It runs from 0 to 500, with higher
            values indicating greater levels of air pollution and greater health concerns.
          </p>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mt-6">
            {[
              { range: '0-50', name: 'Good', color: '#00E400', desc: 'Air quality is satisfactory' },
              { range: '51-100', name: 'Moderate', color: '#FFFF00', desc: 'Acceptable air quality' },
              { range: '101-150', name: 'Unhealthy for Sensitive Groups', color: '#FF7E00', desc: 'Sensitive groups may be affected' },
              { range: '151-200', name: 'Unhealthy', color: '#FF0000', desc: 'Everyone may be affected' },
              { range: '201-300', name: 'Very Unhealthy', color: '#8F3F97', desc: 'Health alert for everyone' },
              { range: '301-500', name: 'Hazardous', color: '#7E0023', desc: 'Emergency conditions' },
            ].map((item, index) => (
              <div key={index} className="p-4 bg-gray-50 dark:bg-gray-700 rounded-lg">
                <div className="flex items-center space-x-2 mb-2">
                  <div
                    className="w-4 h-4 rounded-full"
                    style={{ backgroundColor: item.color }}
                  />
                  <span className="font-medium text-gray-900 dark:text-white">
                    {item.name}
                  </span>
                </div>
                <p className="text-sm text-gray-500 dark:text-gray-400">
                  {item.range}
                </p>
                <p className="text-sm text-gray-600 dark:text-gray-300 mt-1">
                  {item.desc}
                </p>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Pollutants */}
      <div className="card">
        <h2 className="text-xl font-semibold text-gray-900 dark:text-white mb-4">
          Common Air Pollutants
        </h2>
        <div className="space-y-4 text-gray-600 dark:text-gray-300">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <h3 className="font-medium text-gray-900 dark:text-white mb-2">PM2.5</h3>
              <p className="text-sm">
                Fine particulate matter with a diameter of 2.5 micrometers or less. These particles can penetrate deep into
                the lungs and even enter the bloodstream, causing serious health problems.
              </p>
            </div>
            <div>
              <h3 className="font-medium text-gray-900 dark:text-white mb-2">PM10</h3>
              <p className="text-sm">
                Coarse particulate matter with a diameter of 10 micrometers or less. These particles can irritate the eyes,
                nose, and throat, and aggravate respiratory conditions.
              </p>
            </div>
            <div>
              <h3 className="font-medium text-gray-900 dark:text-white mb-2">CO (Carbon Monoxide)</h3>
              <p className="text-sm">
                A colorless, odorless gas produced by incomplete combustion. High levels can reduce oxygen delivery to
                the body's organs and tissues.
              </p>
            </div>
            <div>
              <h3 className="font-medium text-gray-900 dark:text-white mb-2">NO₂ (Nitrogen Dioxide)</h3>
              <p className="text-sm">
                A reddish-brown gas with a sharp, biting odor. It contributes to the formation of smog and acid rain,
                and can irritate the lungs.
              </p>
            </div>
            <div>
              <h3 className="font-medium text-gray-900 dark:text-white mb-2">SO₂ (Sulfur Dioxide)</h3>
              <p className="text-sm">
                A colorless gas with a pungent odor. It is produced by burning fossil fuels and can cause respiratory
                problems and contribute to acid rain.
              </p>
            </div>
            <div>
              <h3 className="font-medium text-gray-900 dark:text-white mb-2">O₃ (Ozone)</h3>
              <p className="text-sm">
                A gas that occurs both in the Earth's upper atmosphere and at ground level. Ground-level ozone is a
                harmful air pollutant that can cause respiratory issues.
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* How Predictions Work */}
      <div className="card">
        <h2 className="text-xl font-semibold text-gray-900 dark:text-white mb-4">
          How Our Predictions Work
        </h2>
        <div className="space-y-4 text-gray-600 dark:text-gray-300">
          <p>
            Our air quality predictions are generated using advanced machine learning models that analyze historical data
            and various environmental factors to forecast future AQI levels.
          </p>
          <div className="space-y-3">
            <div className="flex items-start space-x-3">
              <div className="w-8 h-8 bg-primary-100 dark:bg-primary-900 rounded-full flex items-center justify-center flex-shrink-0">
                <span className="text-primary-600 dark:text-primary-400 font-bold">1</span>
              </div>
              <div>
                <h3 className="font-medium text-gray-900 dark:text-white">Data Collection</h3>
                <p className="text-sm">
                  We collect historical air quality data, weather information, and pollutant measurements from various
                  sources.
                </p>
              </div>
            </div>
            <div className="flex items-start space-x-3">
              <div className="w-8 h-8 bg-primary-100 dark:bg-primary-900 rounded-full flex items-center justify-center flex-shrink-0">
                <span className="text-primary-600 dark:text-primary-400 font-bold">2</span>
              </div>
              <div>
                <h3 className="font-medium text-gray-900 dark:text-white">Feature Engineering</h3>
                <p className="text-sm">
                  Our system processes and transforms the raw data into meaningful features that help the models learn
                  patterns and relationships.
                </p>
              </div>
            </div>
            <div className="flex items-start space-x-3">
              <div className="w-8 h-8 bg-primary-100 dark:bg-primary-900 rounded-full flex items-center justify-center flex-shrink-0">
                <span className="text-primary-600 dark:text-primary-400 font-bold">3</span>
              </div>
              <div>
                <h3 className="font-medium text-gray-900 dark:text-white">Model Training</h3>
                <p className="text-sm">
                  We train multiple machine learning models including Linear Regression, Random Forest, and LSTM neural
                  networks to predict AQI values.
                </p>
              </div>
            </div>
            <div className="flex items-start space-x-3">
              <div className="w-8 h-8 bg-primary-100 dark:bg-primary-900 rounded-full flex items-center justify-center flex-shrink-0">
                <span className="text-primary-600 dark:text-primary-400 font-bold">4</span>
              </div>
              <div>
                <h3 className="font-medium text-gray-900 dark:text-white">Model Selection</h3>
                <p className="text-sm">
                  We compare model performance using metrics like RMSE, MAE, and R² score, and automatically select the
                  best-performing model for predictions.
                </p>
              </div>
            </div>
            <div className="flex items-start space-x-3">
              <div className="w-8 h-8 bg-primary-100 dark:bg-primary-900 rounded-full flex items-center justify-center flex-shrink-0">
                <span className="text-primary-600 dark:text-primary-400 font-bold">5</span>
              </div>
              <div>
                <h3 className="font-medium text-gray-900 dark:text-white">Prediction Generation</h3>
                <p className="text-sm">
                  The selected model generates AQI forecasts for the requested time period, providing confidence scores
                  for each prediction.
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Technology Stack */}
      <div className="card">
        <h2 className="text-xl font-semibold text-gray-900 dark:text-white mb-4">
          Technology Stack
        </h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 text-gray-600 dark:text-gray-300">
          <div>
            <h3 className="font-medium text-gray-900 dark:text-white mb-2">Frontend</h3>
            <ul className="list-disc list-inside space-y-1 text-sm">
              <li>React.js</li>
              <li>Tailwind CSS</li>
              <li>React Router</li>
              <li>Axios</li>
              <li>Chart.js</li>
            </ul>
          </div>
          <div>
            <h3 className="font-medium text-gray-900 dark:text-white mb-2">Backend</h3>
            <ul className="list-disc list-inside space-y-1 text-sm">
              <li>Python</li>
              <li>Flask</li>
              <li>Flask REST API</li>
              <li>SQLAlchemy</li>
              <li>PostgreSQL</li>
            </ul>
          </div>
          <div>
            <h3 className="font-medium text-gray-900 dark:text-white mb-2">Machine Learning</h3>
            <ul className="list-disc list-inside space-y-1 text-sm">
              <li>Pandas</li>
              <li>NumPy</li>
              <li>Scikit-learn</li>
              <li>TensorFlow/Keras</li>
              <li>Joblib</li>
            </ul>
          </div>
          <div>
            <h3 className="font-medium text-gray-900 dark:text-white mb-2">Data Sources</h3>
            <ul className="list-disc list-inside space-y-1 text-sm">
              <li>OpenWeatherMap API</li>
              <li>OpenAQ API</li>
              <li>Historical CSV datasets</li>
            </ul>
          </div>
        </div>
      </div>

      {/* Disclaimer */}
      <div className="bg-amber-50 dark:bg-amber-900/20 border border-amber-200 dark:border-amber-800 rounded-lg p-6">
        <h2 className="text-lg font-semibold text-amber-900 dark:text-amber-200 mb-2">
          Disclaimer
        </h2>
        <p className="text-sm text-amber-800 dark:text-amber-300">
          The air quality data and predictions provided by this application are for informational purposes only.
          While we strive to provide accurate information, actual air quality may vary due to changing conditions and
          unforeseen events. For critical health decisions, please consult official air quality monitoring services and
          healthcare professionals.
        </p>
      </div>
    </div>
  );
};

export default About;
