import { Stack } from 'expo-router';
import { GestureHandlerRootView } from 'react-native-gesture-handler';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { SafeAreaProvider } from 'react-native-safe-area-context';
import { KeyboardProvider } from 'react-native-keyboard-controller';
import { StatusBar } from 'expo-status-bar';
import { SetuProvider } from '@/context/SetuContext';
import {
  useFonts,
  DMSans_400Regular,
  DMSans_500Medium,
  DMSans_700Bold,
} from '@expo-google-fonts/dm-sans';
import {
  PlayfairDisplay_400Regular,
  PlayfairDisplay_700Bold,
} from '@expo-google-fonts/playfair-display';
import * as SplashScreen from 'expo-splash-screen';
import { useEffect, useState } from 'react';

SplashScreen.preventAutoHideAsync().catch(() => {});

const queryClient = new QueryClient();

// Dismiss splash after at most this many ms regardless of init state.
const SPLASH_TIMEOUT_MS = 4000;

function hideSplash() {
  SplashScreen.hideAsync().catch(() => {});
}

export default function RootLayout() {
  const [fontsLoaded, fontError] = useFonts({
    DMSans_400Regular,
    DMSans_500Medium,
    DMSans_700Bold,
    PlayfairDisplay_400Regular,
    PlayfairDisplay_700Bold,
  });

  // Track whether we've dismissed the splash so we only render once ready.
  const [splashHidden, setSplashHidden] = useState(false);

  // Hide splash as soon as fonts are done (success OR error — fallback to system fonts).
  useEffect(() => {
    if (fontsLoaded || fontError) {
      hideSplash();
      setSplashHidden(true);
    }
  }, [fontsLoaded, fontError]);

  // Safety net: always hide splash within SPLASH_TIMEOUT_MS no matter what.
  useEffect(() => {
    const timer = setTimeout(() => {
      hideSplash();
      setSplashHidden(true);
    }, SPLASH_TIMEOUT_MS);
    return () => clearTimeout(timer);
  }, []);

  // Keep rendering null only while we are still waiting AND within timeout window.
  if (!splashHidden && !fontsLoaded && !fontError) {
    return null;
  }

  return (
    <GestureHandlerRootView style={{ flex: 1 }}>
      <SafeAreaProvider>
        <KeyboardProvider>
          <QueryClientProvider client={queryClient}>
            <SetuProvider>
              <StatusBar style="auto" />
              <Stack>
                <Stack.Screen name="index" options={{ headerShown: false }} />
                <Stack.Screen name="(tabs)" options={{ headerShown: false }} />
                <Stack.Screen
                  name="scan"
                  options={{
                    headerShown: false,
                    presentation: 'fullScreenModal',
                  }}
                />
                <Stack.Screen
                  name="safety"
                  options={{
                    headerShown: false,
                  }}
                />
                <Stack.Screen name="+not-found" options={{ title: 'Not found' }} />
              </Stack>
            </SetuProvider>
          </QueryClientProvider>
        </KeyboardProvider>
      </SafeAreaProvider>
    </GestureHandlerRootView>
  );
}
