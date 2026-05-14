import { Stack, useLocalSearchParams } from 'expo-router';
import { FlatList, Image, SafeAreaView, StyleSheet, Text, View } from 'react-native';
import { RESTURANTS } from '../data';
const RestaurantDetails = () => {

    // get ID  from the url 
    const { id } = useLocalSearchParams();

    // find a matching restaurant for the ID of the restaurant you selected.
    const restaurant = RESTURANTS.find(item => item.id === id);


    if (restaurant) {
        <View style={styles.center} >
            <Text style={styles.title}>Restaurant Not Found</Text>
        </View>
    }

    const mockMenu = ["Signature Dish", "Popular Combo", "House Special Side", "Beverage Deal"];


    return (
        <SafeAreaView style={styles.container}>
            <Stack.Screen 
            options={{
                title: restaurant.name
            }}
            />

            <Image 
            source={{uri: restaurant.image}}
            style={styles.banner}
            />

            <View style={styles.infoBlock}>
                <Text style={styles.title}>{restaurant.name}</Text>
                <Text style={styles.subtext}>{restaurant.category} • ⭐ {restaurant.rating} • {restaurant.time}</Text>
            </View>

            <Text style={styles.sectionHeader}>Menu Items</Text>
            <FlatList 
            data={mockMenu}
            keyExtractor={(item) => item}
            renderItem={({ item }) => (
                <View style={styles.menuItem}>
                    <Text style={styles.menuItemText}>{item}</Text>
                    <Text style={styles.menuItemPrice}>{restaurant.price}</Text>
                </View>
            )}
            />
        </SafeAreaView>

    )
}

export default RestaurantDetails

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#FFFFFF' },
  center: { flex: 1, justifyContent: 'center', alignItems: 'center' },
  banner: { width: '100%', height: 220 },
  infoBlock: { padding: 16, borderBottomWidth: 1, borderBottomColor: '#F1F2F6' },
  title: { fontSize: 24, fontWeight: 'bold', color: '#2F3542' },
  subtext: { fontSize: 14, color: '#57606F', marginTop: 4 },
  sectionHeader: { fontSize: 18, fontWeight: '700', padding: 16, backgroundColor: '#F8F9FA' },
  menuItem: { flexDirection: 'row', justifyContent: 'space-between', padding: 16, borderBottomWidth: 1, borderBottomColor: '#F1F2F6' },
  menuItemText: { fontSize: 16, fontWeight: '500' },
  menuItemPrice: { fontSize: 16, color: '#FF4757', fontWeight: '600' }
});