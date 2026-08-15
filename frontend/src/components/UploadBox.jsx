import { useState } from "react";
import axios from "axios";
import TopLeadsTable from "./TopLeadsTable";
import DownloadButton from "./DownloadButton";

function UploadBox() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [summary, setSummary] = useState(null);
  const [topLeads, setTopLeads] = useState(null);

  const handleUpload = async () => {
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    try {
      setLoading(true);

      const response = await axios.post(
        "http://127.0.0.1:5000/upload",
        formData,
      );

      setSummary(response.data.summary);
      setTopLeads(response.data.top_leads);
    } catch (error) {
      console.error("Upload Error:", error);

      if (error.response) {
        console.error("Status:", error.response.status);
        console.error("Data:", error.response.data);
        alert(`Upload failed: ${error.response.status}`);
      } else if (error.request) {
        console.error("No response received:", error.request);
        alert("Could not reach the Flask server.");
      } else {
        console.error("Error:", error.message);
        alert(error.message);
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <label className="block mt-8 cursor-pointer">
        <div className="p-8 border-2 border-gray-300 hover:border-black border-dashed rounded-xl text-center transition">
          <p className="font-medium">Click to upload a CSV</p>

          <p className="mt-2 text-gray-500 text-sm">Drag and drop also works</p>

          {file && (
            <p className="mt-4 font-medium text-green-600">{file.name}</p>
          )}
        </div>

        <input
          type="file"
          accept=".csv"
          className="hidden"
          onChange={(e) => setFile(e.target.files[0])}
        />
      </label>

      <button
        onClick={handleUpload}
        disabled={!file || loading}
        className="bg-black disabled:opacity-50 mt-4 px-6 py-3 rounded-lg text-white"
      >
        {loading ? "Analysing..." : "Analyse Leads"}
      </button>

      {loading && (
        <div className="flex items-center gap-3 bg-blue-50 mt-6 p-4 border border-blue-200 rounded-lg">
          <div className="border-2 border-blue-600 border-t-transparent rounded-full w-5 h-5 animate-spin"></div>

          <span className="text-blue-700">Analysing your leads...</span>
        </div>
      )}

      {summary && (
        <div className="bg-green-50 mt-6 px-4 py-3 border border-green-200 rounded-lg text-green-700">
          Analysis completed successfully.
        </div>
      )}

      {summary && (
        <div>
          <div className="gap-4 grid grid-cols-2 mt-8">
            <div className="bg-gray-100 p-4 rounded-lg">
              <p className="text-gray-500 text-sm">Total Leads</p>
              <h2 className="font-bold text-2xl">{summary.total_leads}</h2>
            </div>

            <div className="bg-green-100 p-4 rounded-lg">
              <p className="text-gray-500 text-sm">Contact Now</p>
              <h2 className="font-bold text-2xl">{summary.contact_now}</h2>
            </div>

            <div className="bg-yellow-100 p-4 rounded-lg">
              <p className="text-gray-500 text-sm">Nurture</p>
              <h2 className="font-bold text-2xl">{summary.nurture}</h2>
            </div>

            <div className="bg-red-100 p-4 rounded-lg">
              <p className="text-gray-500 text-sm">Disqualify</p>
              <h2 className="font-bold text-2xl">{summary.disqualify}</h2>
            </div>
          </div>
          {topLeads.length > 0 && <TopLeadsTable leads={topLeads} />}
          {summary && <DownloadButton />}
        </div>
      )}
    </>
  );
}

export default UploadBox;
