
import { useEffect, useState } from "react";

import {
  Activity,
  CalendarDays,
  Database,
  TrendingUp,
  RefreshCw,
} from "lucide-react";

import Sidebar from "./components/SideBar";
import StatCard from "./components/StatCard";
import SalesChart from "./components/SalesChart";
import ForecastChart from "./components/ForecastChart";

import {
  getSummary,
  getSales,
  getForecast,
} from "./services/api";


function formatNumber(value) {
  if (value === null || value === undefined) {
    return "N/A";
  }

  return Number(value).toLocaleString("en-US", {
    maximumFractionDigits: 2,
  });
}


function OverviewPage({ summary, sales, forecast }) {
  return (
    <>
      <section className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-5 mb-8">
        <StatCard
          title="Latest retail sales"
          value={formatNumber(summary.latest_sales)}
          subtitle={`Observation: ${summary.latest_period}`}
          icon={TrendingUp}
        />

        <StatCard
          title="Monthly change"
          value={
            summary.monthly_change_pct === null
              ? "N/A"
              : `${formatNumber(summary.monthly_change_pct)}%`
          }
          subtitle="Compared with previous observation"
          icon={Activity}
        />

        <StatCard
          title="Total observations"
          value={formatNumber(summary.observations)}
          subtitle="Monthly sales records"
          icon={Database}
        />

        <StatCard
          title="Historical coverage"
          value={`${summary.start_period} – ${summary.end_period}`}
          subtitle="Available data period"
          icon={CalendarDays}
        />
      </section>

      <section className="space-y-6">
        <SalesChart data={sales} />

        <ForecastChart
          historical={sales}
          forecast={forecast}
        />
      </section>
    </>
  );
}


function SalesPage({ sales }) {
  return (
    <div className="space-y-6">
      <SalesChart data={sales} />

      <div className="bg-white border rounded-2xl p-5 overflow-x-auto">
        <h2 className="font-semibold mb-4">Historical sales records</h2>

        <table className="w-full text-sm">
          <thead>
            <tr className="border-b text-gray-500">
              <th className="text-left py-3">Month</th>
              <th className="text-right py-3">Sales</th>
            </tr>
          </thead>

          <tbody>
            {sales.map((item) => (
              <tr key={item.time} className="border-b last:border-0">
                <td className="py-3">
                  {new Date(item.time).toLocaleDateString("en-US", {
                    month: "long",
                    year: "numeric",
                    timeZone: "UTC",
                  })}
                </td>

                <td className="py-3 text-right font-medium">
                  {formatNumber(item.sales)}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}


function ForecastPage({ sales, forecast }) {
  return (
    <div className="space-y-6">
      <div className="bg-white border rounded-2xl p-5">
        <h2 className="font-semibold">Forecast methodology</h2>
        <p className="text-sm text-gray-500 mt-2">
          Holt-Winters Exponential Smoothing with additive trend
          and 12-month additive seasonality.
        </p>
        <p className="text-xs text-orange-700 mt-3">
          Predictions are estimates, not guaranteed future sales.
        </p>
      </div>

      <ForecastChart
        historical={sales}
        forecast={forecast}
      />

      <div className="bg-white border rounded-2xl p-5 overflow-x-auto">
        <h2 className="font-semibold mb-4">Forecast results</h2>

        <table className="w-full text-sm">
          <thead>
            <tr className="border-b text-gray-500">
              <th className="text-left py-3">Month</th>
              <th className="text-right py-3">Forecast sales</th>
            </tr>
          </thead>

          <tbody>
            {forecast.map((item) => (
              <tr key={item.time} className="border-b last:border-0">
                <td className="py-3">
                  {new Date(item.time).toLocaleDateString("en-US", {
                    month: "long",
                    year: "numeric",
                    timeZone: "UTC",
                  })}
                </td>

                <td className="py-3 text-right font-semibold">
                  {formatNumber(item.forecast_sales)}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}


function ExplorerPage({ sales }) {
  return (
    <div className="bg-white border rounded-2xl p-5 overflow-x-auto">
      <div className="mb-5">
        <h2 className="font-semibold">Retail Data Explorer</h2>
        <p className="text-sm text-gray-500 mt-1">
          Browse national monthly retail sales retrieved from PostgreSQL.
        </p>
      </div>

      <table className="w-full text-sm">
        <thead>
          <tr className="border-b text-gray-500">
            <th className="text-left py-3">Observation date</th>
            <th className="text-right py-3">Sales value</th>
          </tr>
        </thead>

        <tbody>
          {sales.map((item) => (
            <tr key={item.time} className="border-b last:border-0">
              <td className="py-3">{item.time}</td>
              <td className="py-3 text-right">
                {formatNumber(item.sales)}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}


const pageTitles = {
  overview: "Retail Intelligence Dashboard",
  sales: "Sales Analytics",
  forecast: "Retail Sales Forecasting",
  explorer: "Retail Data Explorer",
};


export default function App() {
  const [activePage, setActivePage] = useState("overview");

  const [summary, setSummary] = useState(null);
  const [sales, setSales] = useState([]);
  const [forecast, setForecast] = useState([]);

  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  async function loadDashboard() {
    setLoading(true);
    setError(null);

    try {
      const [summaryData, salesData, forecastData] =
        await Promise.all([
          getSummary(),
          getSales(),
          getForecast(6),
        ]);

      setSummary(summaryData);
      setSales(salesData.data);
      setForecast(forecastData.data);
    } catch (err) {
      setError(err.message || "Unable to load dashboard data.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadDashboard();
  }, []);

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <RefreshCw className="animate-spin text-emerald-600" />
        <span className="ml-3">Loading dashboard...</span>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen flex flex-col items-center justify-center gap-4">
        <p className="text-red-600">{error}</p>

        <button
          onClick={loadDashboard}
          className="bg-emerald-600 text-white px-5 py-2 rounded-lg"
        >
          Retry
        </button>
      </div>
    );
  }

  let pageContent;

  switch (activePage) {
    case "sales":
      pageContent = <SalesPage sales={sales} />;
      break;

    case "forecast":
      pageContent = (
        <ForecastPage sales={sales} forecast={forecast} />
      );
      break;

    case "explorer":
      pageContent = <ExplorerPage sales={sales} />;
      break;

    default:
      pageContent = (
        <OverviewPage
          summary={summary}
          sales={sales}
          forecast={forecast}
        />
      );
  }

  return (
    <div className="min-h-screen flex bg-[#f8fafc]">
      <Sidebar
        activePage={activePage}
        onNavigate={setActivePage}
      />

      <main className="flex-1 min-w-0 p-5 md:p-9">
        <header className="flex flex-wrap items-center justify-between gap-4 mb-9">
          <div>
            <p className="text-sm text-gray-500">
              Analytics / {pageTitles[activePage]}
            </p>

            <h1 className="text-3xl font-bold text-gray-900 mt-2">
              {pageTitles[activePage]}
            </h1>

            <p className="text-gray-500 mt-2">
              US national retail market performance and forecasting.
            </p>
          </div>

          <button
            onClick={loadDashboard}
            className="flex items-center gap-2 bg-white border px-4 py-2.5 rounded-xl text-sm hover:bg-gray-50"
          >
            <RefreshCw size={16} />
            Refresh data
          </button>
        </header>

        {pageContent}

        <footer className="text-xs text-gray-400 flex flex-wrap justify-between gap-2 mt-8">
          <span>Data source: US Census Bureau — MRTS</span>
          <span>Model: Holt-Winters Exponential Smoothing</span>
        </footer>
      </main>
    </div>
  );
}
