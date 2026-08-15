function DownloadButton() {
  const handleDownload = () => {
    window.open("http://127.0.0.1:5000/download", "_blank");
  };

  return (
    <button
      onClick={handleDownload}
      className="bg-blue-600 hover:bg-blue-700 mt-6 py-3 rounded-lg w-full font-medium text-white transition"
    >
      Download Qualified Leads
    </button>
  );
}

export default DownloadButton;
