import "./App.css";
import UploadBox from "./components/UploadBox";

function App() {
  return (
    <div className="flex justify-center items-center bg-gray-50 p-8 min-h-screen">
      <div className="bg-white shadow-lg p-8 rounded-xl w-full max-w-3xl">
        <h1 className="mb-2 font-bold text-3xl">Lead Triage System</h1>

        <p className="text-gray-600">
          Upload a CSV and automatically qualify your leads.
        </p>

        <UploadBox />
      </div>
    </div>
  );
}

export default App;
