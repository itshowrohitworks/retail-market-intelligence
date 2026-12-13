
import {
  LayoutDashboard,
  ChartNoAxesCombined,
  TrendingUp,
  Database,
  BarChart3,
} from "lucide-react";

const navigation = [
  { id: "overview", label: "Overview", icon: LayoutDashboard },
  { id: "sales", label: "Sales Analytics", icon: ChartNoAxesCombined },
  { id: "forecast", label: "Forecasting", icon: TrendingUp },
  { id: "explorer", label: "Data Explorer", icon: Database },
];

export default function Sidebar({ activePage, onNavigate }) {
  return (
    <aside className="w-64 shrink-0 bg-[#111827] text-white min-h-screen p-6 hidden md:flex flex-col">
      <div className="flex items-center gap-3 mb-12">
        <div className="bg-emerald-500 p-2 rounded-xl">
          <BarChart3 size={23} />
        </div>

        <div>
          <h1 className="font-bold text-sm">Retail Intelligence</h1>
          <p className="text-xs text-gray-400">Market Analytics</p>
        </div>
      </div>

      <p className="text-xs uppercase tracking-widest text-gray-500 mb-4">
        Workspace
      </p>

      <nav className="space-y-2">
        {navigation.map((item) => {
          const Icon = item.icon;
          const isActive = activePage === item.id;

          return (
            <button
              key={item.id}
              type="button"
              onClick={() => onNavigate(item.id)}
              aria-current={isActive ? "page" : undefined}
              className={`w-full flex items-center gap-3 p-3 rounded-lg text-sm text-left transition-colors ${
                isActive
                  ? "bg-emerald-500 text-white"
                  : "text-gray-400 hover:bg-gray-800 hover:text-white"
              }`}
            >
              <Icon size={19} />
              {item.label}
            </button>
          );
        })}
      </nav>

      <div className="mt-auto text-xs text-gray-500">
        <p>Data source</p>
        <p className="text-gray-300 mt-1">US Census Bureau</p>
        <p className="mt-5">Retail Intelligence v1.0</p>
      </div>
    </aside>
  );
}
