
import {
  ResponsiveContainer,
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
} from "recharts";

export default function SalesChart({ data }) {
  const formatted = data.map((item) => ({
    ...item,
    month: new Date(item.time).toLocaleDateString(
      "en-US",
      { month: "short", year: "2-digit", timeZone: "UTC" }
    ),
  }));

  return (
    <div className="bg-white border border-gray-200 rounded-2xl p-5 shadow-sm">
      <div className="mb-6">
        <h3 className="font-semibold text-gray-900">
          Monthly Retail Sales
        </h3>
        <p className="text-sm text-gray-500 mt-1">
          Historical national retail trade
        </p>
      </div>

      <div className="h-80">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={formatted}>
            <CartesianGrid strokeDasharray="3 3" stroke="#e5e7eb" />

            <XAxis
              dataKey="month"
              tick={{ fontSize: 11 }}
              minTickGap={25}
            />

            <YAxis
              tick={{ fontSize: 11 }}
              tickFormatter={(value) =>
                `${(value / 1000).toFixed(0)}K`
              }
            />

            <Tooltip
              formatter={(value) =>
                Number(value).toLocaleString("en-US", {
                  maximumFractionDigits: 2,
                })
              }
            />

            <Line
              type="monotone"
              dataKey="sales"
              stroke="#059669"
              strokeWidth={2.5}
              dot={false}
              activeDot={{ r: 5 }}
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
