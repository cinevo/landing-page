"use client"

import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Check, Play, Zap, Clock, Star, ArrowRight, Users } from "lucide-react"

export default function CinevoLanding() {
  return (
    <div className="min-h-screen bg-background text-foreground">
      <header className="border-b border-border bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/80 sticky top-0 z-50">
        <div className="container mx-auto px-6 py-5 flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <img src="/images/cinevo-logo.png" alt="Cinevo Logo" className="h-12 w-auto" />
          </div>
          <nav className="hidden md:flex items-center space-x-10">
            <a href="#features" className="text-cinevo-text-gray hover:text-cinevo-pink transition-colors font-medium">
              How It Works
            </a>
            <a href="#pricing" className="text-cinevo-text-gray hover:text-cinevo-pink transition-colors font-medium">
              Pricing
            </a>
            <a
              href="#testimonials"
              className="text-cinevo-text-gray hover:text-cinevo-pink transition-colors font-medium"
            >
              Success Stories
            </a>
            <Button variant="outline" size="sm" className="border-border hover:border-cinevo-pink bg-transparent">
              Sign In
            </Button>
          </nav>
        </div>
      </header>

      <section className="relative py-32 px-6 hero-gradient overflow-hidden">
        <div className="container mx-auto text-center max-w-6xl relative z-10">
          <h1 className="text-7xl md:text-8xl font-bold mb-10 leading-[0.9] tracking-tight">
            <span className="text-cinevo-text-gray">From</span>
            <br />
            <span className="bg-gradient-to-r from-cinevo-pink to-cinevo-bright-pink bg-clip-text text-transparent">
              Static to Cinematic
            </span>
            <br />
            <span className="text-cinevo-text-gray">In Minutes</span>
          </h1>
          <p className="text-2xl text-cinevo-text-gray/80 mb-16 max-w-4xl mx-auto leading-relaxed font-light">
            Transform boring car listings into professional cinematic videos that actually sell vehicles. Automated AI
            technology that works 24/7 for Australian car yards.
          </p>
          <div className="flex flex-col sm:flex-row gap-8 justify-center mb-20">
            <Button
              size="lg"
              className="text-xl px-12 py-8 bg-cinevo-pink hover:bg-cinevo-pink/90 shadow-xl shadow-cinevo-pink/20 rounded-xl"
            >
              Start Your Transformation <ArrowRight className="ml-3 w-6 h-6" />
            </Button>
            <Button
              size="lg"
              variant="outline"
              className="text-xl px-12 py-8 border-2 border-border hover:border-cinevo-pink rounded-xl bg-transparent"
            >
              Watch Demo Video <Play className="ml-3 w-6 h-6" />
            </Button>
          </div>
          <div className="flex items-center justify-center space-x-16 text-lg text-cinevo-text-gray/70">
            <div className="flex items-center">
              <Clock className="w-6 h-6 mr-4 text-cinevo-bright-pink" />
              5-minute setup
            </div>
            <div className="flex items-center">
              <Zap className="w-6 h-6 mr-4 text-cinevo-bright-pink" />
              Instant transformation
            </div>
            <div className="flex items-center">
              <Star className="w-6 h-6 mr-4 text-cinevo-bright-pink" />
              Cinema-quality results
            </div>
          </div>
        </div>
      </section>

      <section id="features" className="py-32 px-6 bg-cinevo-light-gray">
        <div className="container mx-auto">
          <div className="text-center mb-24">
            <h2 className="text-6xl font-bold mb-8 text-cinevo-text-gray tracking-tight">
              The Static to Cinematic Process
            </h2>
            <p className="text-2xl text-cinevo-text-gray/70 max-w-4xl mx-auto font-light leading-relaxed">
              Watch your static car listings transform into professional cinematic videos that capture attention, build
              trust, and drive sales. No technical skills required.
            </p>
          </div>
          <div className="grid md:grid-cols-3 gap-12 max-w-7xl mx-auto">
            <Card className="bg-background border-0 shadow-lg hover:shadow-xl transition-all duration-300 group p-8">
              <CardHeader className="pb-8 px-0">
                <div className="w-20 h-20 bg-cinevo-bright-pink/10 rounded-2xl flex items-center justify-center mb-8 group-hover:bg-cinevo-bright-pink/20 transition-colors">
                  <Zap className="w-10 h-10 text-cinevo-bright-pink" />
                </div>
                <CardTitle className="text-3xl text-cinevo-text-gray mb-4">Automated Detection</CardTitle>
                <CardDescription className="text-xl text-cinevo-text-gray/70 leading-relaxed font-light">
                  Our AI monitors your website 24/7, instantly detecting new vehicle listings and extracting all
                  relevant details including photos, specifications, and pricing.
                </CardDescription>
              </CardHeader>
            </Card>
            <Card className="bg-background border-0 shadow-lg hover:shadow-xl transition-all duration-300 group p-8">
              <CardHeader className="pb-8 px-0">
                <div className="w-20 h-20 bg-cinevo-pink/10 rounded-2xl flex items-center justify-center mb-8 group-hover:bg-cinevo-pink/20 transition-colors">
                  <Star className="w-10 h-10 text-cinevo-pink" />
                </div>
                <CardTitle className="text-3xl text-cinevo-text-gray mb-4">Cinematic Production</CardTitle>
                <CardDescription className="text-xl text-cinevo-text-gray/70 leading-relaxed font-light">
                  Professional Australian voiceovers, dynamic transitions, and cinematic effects transform static photos
                  into compelling video content that rivals $2,000+ productions.
                </CardDescription>
              </CardHeader>
            </Card>
            <Card className="bg-background border-0 shadow-lg hover:shadow-xl transition-all duration-300 group p-8">
              <CardHeader className="pb-8 px-0">
                <div className="w-20 h-20 bg-cinevo-bright-pink/10 rounded-2xl flex items-center justify-center mb-8 group-hover:bg-cinevo-bright-pink/20 transition-colors">
                  <Users className="w-10 h-10 text-cinevo-bright-pink" />
                </div>
                <CardTitle className="text-3xl text-cinevo-text-gray mb-4">Instant Distribution</CardTitle>
                <CardDescription className="text-xl text-cinevo-text-gray/70 leading-relaxed font-light">
                  Videos are automatically delivered to your dashboard within 5 minutes, ready for immediate use across
                  social media, websites, and direct customer communications.
                </CardDescription>
              </CardHeader>
            </Card>
          </div>
        </div>
      </section>

      <section id="pricing" className="relative py-32 px-6 bg-background">
        <div className="container mx-auto relative z-10">
          <div className="text-center mb-24">
            <h2 className="text-6xl font-bold mb-8 text-cinevo-text-gray tracking-tight">Choose Your Plan</h2>
            <p className="text-2xl text-cinevo-text-gray/70 font-light">
              Fair pricing that works for operators of all sizes
            </p>
          </div>
          <div className="grid md:grid-cols-3 gap-12 max-w-7xl mx-auto">
            {/* Lite Plan */}
            <Card className="bg-background border-2 border-border hover:border-cinevo-pink/30 transition-all duration-300 p-8">
              <CardHeader className="pb-8 px-0">
                <CardTitle className="text-3xl text-cinevo-text-gray mb-2">Lite</CardTitle>
                <CardDescription className="text-xl font-light">
                  Ideal for small and independent operators
                </CardDescription>
                <div className="mt-8">
                  <span className="text-6xl font-bold text-cinevo-text-gray">$49</span>
                  <span className="text-cinevo-text-gray/60 text-xl font-light">/month</span>
                </div>
              </CardHeader>
              <CardContent className="pb-8 px-0">
                <ul className="space-y-6">
                  <li className="flex items-center">
                    <Check className="w-6 h-6 text-cinevo-bright-pink mr-5 flex-shrink-0" />
                    <span className="text-cinevo-text-gray text-lg">Up to 10 videos/month</span>
                  </li>
                  <li className="flex items-center">
                    <Check className="w-6 h-6 text-cinevo-bright-pink mr-5 flex-shrink-0" />
                    <span className="text-cinevo-text-gray text-lg">Professional voiceover</span>
                  </li>
                  <li className="flex items-center">
                    <Check className="w-6 h-6 text-cinevo-bright-pink mr-5 flex-shrink-0" />
                    <span className="text-cinevo-text-gray text-lg">HD video quality</span>
                  </li>
                  <li className="flex items-center">
                    <Check className="w-6 h-6 text-cinevo-bright-pink mr-5 flex-shrink-0" />
                    <span className="text-cinevo-text-gray text-lg">Email support</span>
                  </li>
                </ul>
              </CardContent>
              <CardFooter className="px-0">
                <Button
                  className="w-full py-4 text-lg bg-transparent"
                  variant="outline"
                  onClick={() => window.open("https://YOUR-SHOPIFY-STORE.myshopify.com/products/cinevo-lite", "_blank")}
                >
                  Start Free Trial
                </Button>
              </CardFooter>
            </Card>

            {/* Professional Plan */}
            <Card className="relative bg-background border-2 border-cinevo-pink shadow-2xl shadow-cinevo-pink/10 scale-105 p-8">
              <div className="absolute -top-5 left-1/2 transform -translate-x-1/2">
                <Badge className="bg-cinevo-pink text-white px-8 py-3 text-lg font-semibold rounded-full">
                  Most Popular
                </Badge>
              </div>
              <CardHeader className="pb-8 px-0 pt-4">
                <CardTitle className="text-3xl text-cinevo-text-gray mb-2">Professional</CardTitle>
                <CardDescription className="text-xl font-light">
                  Ideal for larger operators and dealerships
                </CardDescription>
                <div className="mt-8">
                  <span className="text-6xl font-bold text-cinevo-text-gray">$149</span>
                  <span className="text-cinevo-text-gray/60 text-xl font-light">/month</span>
                </div>
              </CardHeader>
              <CardContent className="pb-8 px-0">
                <ul className="space-y-6">
                  <li className="flex items-center">
                    <Check className="w-6 h-6 text-cinevo-pink mr-5 flex-shrink-0" />
                    <span className="text-cinevo-text-gray text-lg">Up to 50 videos/month</span>
                  </li>
                  <li className="flex items-center">
                    <Check className="w-6 h-6 text-cinevo-pink mr-5 flex-shrink-0" />
                    <span className="text-cinevo-text-gray text-lg">Professional voiceover</span>
                  </li>
                  <li className="flex items-center">
                    <Check className="w-6 h-6 text-cinevo-pink mr-5 flex-shrink-0" />
                    <span className="text-cinevo-text-gray text-lg">4K video quality</span>
                  </li>
                  <li className="flex items-center">
                    <Check className="w-6 h-6 text-cinevo-pink mr-5 flex-shrink-0" />
                    <span className="text-cinevo-text-gray text-lg">Custom branding</span>
                  </li>
                  <li className="flex items-center">
                    <Check className="w-6 h-6 text-cinevo-pink mr-5 flex-shrink-0" />
                    <span className="text-cinevo-text-gray text-lg">Priority support</span>
                  </li>
                </ul>
              </CardContent>
              <CardFooter className="px-0">
                <Button
                  className="w-full py-4 text-lg bg-cinevo-pink hover:bg-cinevo-pink/90 shadow-lg shadow-cinevo-pink/20"
                  onClick={() =>
                    window.open("https://YOUR-SHOPIFY-STORE.myshopify.com/products/cinevo-professional", "_blank")
                  }
                >
                  Start Free Trial
                </Button>
              </CardFooter>
            </Card>

            {/* Elite Plan */}
            <Card className="bg-background border-2 border-border hover:border-cinevo-pink/30 transition-all duration-300 p-8">
              <CardHeader className="pb-8 px-0">
                <CardTitle className="text-3xl text-cinevo-text-gray mb-2">Elite</CardTitle>
                <CardDescription className="text-xl font-light">Ideal for multi-site dealerships</CardDescription>
                <div className="mt-8">
                  <span className="text-6xl font-bold text-cinevo-text-gray">$299</span>
                  <span className="text-cinevo-text-gray/60 text-xl font-light">/month</span>
                </div>
              </CardHeader>
              <CardContent className="pb-8 px-0">
                <ul className="space-y-6">
                  <li className="flex items-center">
                    <Check className="w-6 h-6 text-cinevo-bright-pink mr-5 flex-shrink-0" />
                    <span className="text-cinevo-text-gray text-lg">Up to 150 videos/month</span>
                  </li>
                  <li className="flex items-center">
                    <Check className="w-6 h-6 text-cinevo-bright-pink mr-5 flex-shrink-0" />
                    <span className="text-cinevo-text-gray text-lg">Professional voiceover</span>
                  </li>
                  <li className="flex items-center">
                    <Check className="w-6 h-6 text-cinevo-bright-pink mr-5 flex-shrink-0" />
                    <span className="text-cinevo-text-gray text-lg">Multiple locations</span>
                  </li>
                  <li className="flex items-center">
                    <Check className="w-6 h-6 text-cinevo-bright-pink mr-5 flex-shrink-0" />
                    <span className="text-cinevo-text-gray text-lg">White-label solution</span>
                  </li>
                  <li className="flex items-center">
                    <Check className="w-6 h-6 text-cinevo-bright-pink mr-5 flex-shrink-0" />
                    <span className="text-cinevo-text-gray text-lg">Dedicated account manager</span>
                  </li>
                </ul>
              </CardContent>
              <CardFooter className="px-0">
                <Button
                  className="w-full py-4 text-lg bg-transparent"
                  variant="outline"
                  onClick={() =>
                    window.open("https://YOUR-SHOPIFY-STORE.myshopify.com/products/cinevo-elite", "_blank")
                  }
                >
                  Let's Chat
                </Button>
              </CardFooter>
            </Card>
          </div>
        </div>
      </section>

      <section id="testimonials" className="py-32 px-6 bg-cinevo-light-gray">
        <div className="container mx-auto">
          <div className="text-center mb-24">
            <h2 className="text-6xl font-bold mb-8 text-cinevo-text-gray tracking-tight">Success Stories</h2>
            <p className="text-2xl text-cinevo-text-gray/70 font-light">
              Australian car yards achieving remarkable results with cinematic video content
            </p>
          </div>
          <div className="grid md:grid-cols-2 gap-12 max-w-6xl mx-auto">
            <Card className="bg-background border-0 shadow-lg p-10">
              <CardContent className="p-0">
                <div className="flex items-center mb-8">
                  {[...Array(5)].map((_, i) => (
                    <Star key={i} className="w-7 h-7 text-cinevo-bright-pink fill-current" />
                  ))}
                </div>
                <p className="text-2xl mb-8 text-cinevo-text-gray leading-relaxed font-light">
                  "The transformation is incredible. Cars that used to sit for months now move within weeks. The
                  cinematic quality makes every vehicle look premium and desirable."
                </p>
                <div className="flex items-center">
                  <div className="w-16 h-16 bg-cinevo-pink/10 rounded-full flex items-center justify-center mr-6">
                    <span className="font-semibold text-cinevo-pink text-xl">MJ</span>
                  </div>
                  <div>
                    <p className="font-semibold text-cinevo-text-gray text-xl">Michael Johnson</p>
                    <p className="text-cinevo-text-gray/60 text-lg">Owner, Johnson's Automotive, Brisbane</p>
                  </div>
                </div>
              </CardContent>
            </Card>
            <Card className="bg-background border-0 shadow-lg p-10">
              <CardContent className="p-0">
                <div className="flex items-center mb-8">
                  {[...Array(5)].map((_, i) => (
                    <Star key={i} className="w-7 h-7 text-cinevo-bright-pink fill-current" />
                  ))}
                </div>
                <p className="text-2xl mb-8 text-cinevo-text-gray leading-relaxed font-light">
                  "Set it once and it works perfectly. Every new listing automatically gets a professional video. Our
                  social media engagement has tripled since we started using Cinevo."
                </p>
                <div className="flex items-center">
                  <div className="w-16 h-16 bg-cinevo-bright-pink/10 rounded-full flex items-center justify-center mr-6">
                    <span className="font-semibold text-cinevo-bright-pink text-xl">TC</span>
                  </div>
                  <div>
                    <p className="font-semibold text-cinevo-text-gray text-xl">Tony Chen</p>
                    <p className="text-cinevo-text-gray/60 text-lg">Director, Westside Motors, Perth</p>
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>
        </div>
      </section>

      <section className="py-32 px-6 bg-gradient-to-r from-cinevo-pink to-cinevo-bright-pink">
        <div className="container mx-auto text-center">
          <h2 className="text-6xl font-bold mb-8 text-white tracking-tight">Ready to Transform Your Listings?</h2>
          <p className="text-2xl mb-16 text-white/90 max-w-3xl mx-auto font-light leading-relaxed">
            Join hundreds of Australian car yards already transforming static listings into cinematic sales tools that
            drive real results
          </p>
          <Button
            size="lg"
            variant="secondary"
            className="text-xl px-16 py-8 bg-white text-cinevo-pink hover:bg-white/90 shadow-2xl rounded-xl"
            onClick={() =>
              window.open("https://YOUR-SHOPIFY-STORE.myshopify.com/products/cinevo-professional", "_blank")
            }
          >
            Start Your Free Trial Today
          </Button>
        </div>
      </section>

      <footer className="py-20 px-6 bg-background border-t border-border">
        <div className="container mx-auto">
          <div className="flex flex-col md:flex-row justify-between items-center">
            <div className="flex items-center space-x-3 mb-8 md:mb-0">
              <img src="/images/cinevo-logo.png" alt="Cinevo Logo" className="h-12 w-auto" />
            </div>
            <div className="flex space-x-12 text-cinevo-text-gray/70">
              <a href="#" className="hover:text-cinevo-pink transition-colors text-lg">
                Privacy Policy
              </a>
              <a href="#" className="hover:text-cinevo-pink transition-colors text-lg">
                Terms of Service
              </a>
              <a href="#" className="hover:text-cinevo-pink transition-colors text-lg">
                Contact
              </a>
            </div>
          </div>
          <div className="mt-16 pt-8 border-t border-border text-center text-cinevo-text-gray/60 text-lg">
            © 2024 Cinevo. All rights reserved. Helping Aussie car yards sell more cars with professional videos.
          </div>
        </div>
      </footer>
    </div>
  )
}
