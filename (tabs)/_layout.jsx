import { Ionicons } from "@expo/vector-icons";
import { Tabs } from "expo-router";

export default function TabLayout() {
    return (
        <Tabs
        screenOptions={{
          headerShown: false,
          tabBarActiveTintColor: "#FF4757",
          tabBarInactiveTintColor:"#A4B0BE",
          tabBarLabelStyle: {
            fontSize: 12,
            fontWeight: "600"
          },
          tabBarStyle: {
            height: 60,
            backgroundColor:"#fff",
            borderTopWidth: 1,
            borderTopLeftRadius: 20,
            borderTopRightRadius: 20,
            borderTopColor: "#E4E7EB",
            paddingBottom: 8,
            paddingTop: 8
          },
        }}
        >

{/* each single screen tab */}
            <Tabs.Screen
                name="index"
                options={{
                    title: "Home",
                    tabBarIcon: ({ color, focused, size }) => (
                        <Ionicons 
                        name={focused ? "home" : "home-outline"}
                        size={size || 24}
                        color={color}
                        />
                    )
                }}
            />

            <Tabs.Screen
                name="search"
                options={{
                    title: "Search",
                    tabBarIcon: ({ color, focused, size }) => (
                        <Ionicons 
                        name={focused ? "search" : "search-outline"}
                        size={size || 24}
                        color={color}
                        />
                    )
                }}
            />


        </Tabs>
    )
}