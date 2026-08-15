function TopLeadsTable({ leads }) {
  return (
    <div className="mt-8">
      <h2 className="mb-4 font-semibold text-xl">Top Qualified Leads</h2>

      <div className="border rounded-lg overflow-x-auto">
        <table className="min-w-full">
          <thead className="bg-gray-100">
            <tr>
              <th className="p-3 text-left">Name</th>
              <th className="p-3 text-left">Company</th>
              <th className="p-3 text-left">Title</th>
              <th className="p-3 text-left">Score</th>
              <th className="p-3 text-left">Recommendation</th>
            </tr>
          </thead>

          <tbody>
            {leads.map((lead, index) => (
              <tr key={index} className="hover:bg-gray-50 border-t">
                <td className="p-3">{lead.name}</td>
                <td className="p-3">{lead.company}</td>
                <td className="p-3">{lead.title}</td>
                <td className="p-3 font-semibold">{lead.total_score}</td>

                <td className="p-3">
                  <span
                    className={`px-3 py-1 rounded-full text-sm ${
                      lead.recommendation === "Contact Now"
                        ? "bg-green-100 text-green-700"
                        : lead.recommendation === "Nurture"
                          ? "bg-yellow-100 text-yellow-700"
                          : "bg-red-100 text-red-700"
                    }`}
                  >
                    {lead.recommendation}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default TopLeadsTable;
