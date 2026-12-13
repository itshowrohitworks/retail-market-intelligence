
export default function StatCard({
  title,
  value,
  subtitle,
  icon: Icon,
}) {
  return (
    <div className="bg-white border border-gray-200 rounded-2xl p-5 shadow-sm">
      <div className="flex items-center justify-between">
        <p className="text-sm text-gray-500">{title}</p>

        {Icon && (
          <div className="bg-emerald-50 text-emerald-600 p-2 rounded-lg">
            <Icon size={20} />
          </div>
        )}
      </div>

      <h2 className="text-2xl font-bold text-gray-900 mt-4">
        {value}
      </h2>

      <p className="text-xs text-gray-500 mt-2">
        {subtitle}
      </p>
    </div>
  );
}
