import Navbar from '@/components/Navbar';
import '@/app/globals.css';

export const metadata = {
  title: 'SecureShop | Premium E-Commerce',
  description: 'A secure, scalable e-commerce platform',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="bg-gray-50 text-gray-900 min-h-screen flex flex-col font-sans antialiased">
        <Navbar />
        <main className="flex-grow">
          {children}
        </main>
        <footer className="bg-white border-t border-gray-200 mt-auto">
          <div className="max-w-7xl mx-auto py-12 px-4 sm:px-6 lg:px-8">
            <p className="text-center text-sm text-gray-500">
              &copy; {new Date().getFullYear()} SecureShop, Inc. All rights reserved.
            </p>
          </div>
        </footer>
      </body>
    </html>
  );
}
