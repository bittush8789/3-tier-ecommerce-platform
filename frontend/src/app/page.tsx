'use client';

import Link from 'next/link';
import { motion } from 'framer-motion';

export default function Home() {
  return (
    <div className="relative overflow-hidden">
      <div className="pt-16 pb-80 sm:pt-24 sm:pb-40 lg:pt-40 lg:pb-48">
        <div className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 sm:static">
          <motion.div 
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8 }}
            className="sm:max-w-lg"
          >
            <h1 className="text-4xl font-extrabold tracking-tight text-gray-900 sm:text-6xl">
              Next Generation E-Commerce Platform
            </h1>
            <p className="mt-4 text-xl text-gray-500">
              Experience the fastest, most secure shopping experience. Built on modern Kubernetes infrastructure for enterprise scale.
            </p>
          </motion.div>
          <div>
            <div className="mt-10">
              <div aria-hidden="true" className="pointer-events-none lg:absolute lg:inset-y-0 lg:max-w-7xl lg:mx-auto lg:w-full">
                <div className="absolute transform sm:left-1/2 sm:top-0 sm:translate-x-8 lg:left-1/2 lg:top-1/2 lg:-translate-y-1/2 lg:translate-x-8">
                  <div className="flex items-center space-x-6 lg:space-x-8">
                    <div className="flex-shrink-0 grid grid-cols-1 gap-y-6 lg:gap-y-8">
                      <div className="w-44 h-64 rounded-lg overflow-hidden sm:opacity-0 lg:opacity-100">
                        <div className="w-full h-full bg-indigo-100 animate-pulse rounded-lg"></div>
                      </div>
                      <div className="w-44 h-64 rounded-lg overflow-hidden">
                        <div className="w-full h-full bg-blue-100 animate-pulse rounded-lg delay-100"></div>
                      </div>
                    </div>
                    <div className="flex-shrink-0 grid grid-cols-1 gap-y-6 lg:gap-y-8">
                      <div className="w-44 h-64 rounded-lg overflow-hidden">
                        <div className="w-full h-full bg-purple-100 animate-pulse rounded-lg delay-200"></div>
                      </div>
                      <div className="w-44 h-64 rounded-lg overflow-hidden">
                        <div className="w-full h-full bg-pink-100 animate-pulse rounded-lg delay-300"></div>
                      </div>
                      <div className="w-44 h-64 rounded-lg overflow-hidden">
                        <div className="w-full h-full bg-indigo-200 animate-pulse rounded-lg delay-75"></div>
                      </div>
                    </div>
                    <div className="flex-shrink-0 grid grid-cols-1 gap-y-6 lg:gap-y-8">
                      <div className="w-44 h-64 rounded-lg overflow-hidden">
                        <div className="w-full h-full bg-blue-200 animate-pulse rounded-lg delay-150"></div>
                      </div>
                      <div className="w-44 h-64 rounded-lg overflow-hidden">
                        <div className="w-full h-full bg-purple-200 animate-pulse rounded-lg delay-300"></div>
                      </div>
                    </div>
                  </div>
                </div>
              </div>

              <motion.div
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                transition={{ delay: 0.5, duration: 0.5 }}
              >
                <Link
                  href="/products"
                  className="inline-block text-center bg-indigo-600 border border-transparent rounded-md py-3 px-8 font-medium text-white hover:bg-indigo-700 shadow-lg hover:shadow-xl transition-all duration-300"
                >
                  Shop Collection
                </Link>
              </motion.div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
