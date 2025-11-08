import Head from 'next/head';
import GeoapifyMap from './components/GeoapifyMap';
import ChatbotWidget from './components/ChatbotWidget';

export default function Home() {
  return (
    <>
      <Head>
        <title>LandWise</title>
      </Head>
      <main style={{padding:20}}>
        <h1>LandWise — Land Price Prediction Prototype</h1>
        <p>Drop a pin on the map to get a price prediction. Use the chat widget for questions.</p>
        <GeoapifyMap />
        <ChatbotWidget />
      </main>
    </>
  );
}

