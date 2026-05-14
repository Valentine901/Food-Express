import { useRouter } from 'expo-router';
import { useState } from 'react';
import { FlatList, Image, SafeAreaView, StyleSheet, Text, TextInput, TouchableOpacity, View } from 'react-native';
import { CATEGORY, RESTURANTS } from '../../data';


const Home = () => {
    const [activeCategory, setActiveCategory] = useState("All");
    const [searchQuery, setSearchQuery] = useState("");
    const router = useRouter();


    const filteredRestaurants = RESTURANTS.filter(r => {
            const matchedCategory = r.category.toLowerCase() === activeCategory.toLowerCase() || "all";
            
            const matchedSearchQuery = r.name.toLowerCase().includes(searchQuery.toLowerCase()) || r.category.toLowerCase().includes(searchQuery.toLowerCase());
            return matchedCategory && matchedSearchQuery;
})

 return (
    <SafeAreaView style={styles.container}>
      {/* Header Component */}
      <View style={styles.header}>
        <Text style={styles.logoText}>FoodExpress</Text>
        <TextInput style={styles.searchBar} 
        defaultValue={searchQuery}
        onChangeText={newQuery => setSearchQuery(newQuery)}
        placeholder="Search dishes or restaurants..." />
      </View>

      {/* Horizontal Category List */}
      <View style={styles.categoryContainer}>
        <FlatList
          data={CATEGORY}
          horizontal
          showsHorizontalScrollIndicator={false}
          keyExtractor={(item) => item}
          renderItem={({ item }) => (
            <TouchableOpacity 
              style={[
                styles.categoryButton, 
                activeCategory === item && styles.categoryButtonActive
              ]}
              onPress={() => setActiveCategory(item)}
            >
              <Text style={[
                styles.categoryText, 
                activeCategory === item && styles.categoryTextActive
              ]}>{item}</Text>
            </TouchableOpacity>
          )}
        />
      </View>

      {/* Vertical Restaurant Feed */}
      <FlatList
        data={filteredRestaurants}
        keyExtractor={item => item.id}
        contentContainerStyle={styles.feedContainer}
        renderItem={({ item }) => 
          <TouchableOpacity style={styles.card} onPress={() => router.push(`/${item.id}`)} >
            <Image source={{ uri: item.image }} style={styles.cardImage} />
            <View style={styles.cardDetails}>
              <Text style={styles.cardName}>{item.name}</Text>
              <View style={styles.cardMeta}>
                <Text style={styles.cardRating}>⭐ {item.rating}</Text>
                <Text style={styles.cardDot}>•</Text>
                <Text style={styles.cardTime}>{item.time}</Text>
                <Text style={styles.cardDot}>•</Text>
                <Text style={styles.cardPrice}>{item.price}</Text>
              </View>
            </View>
          </TouchableOpacity>
        }
      />
    </SafeAreaView>
  );
}

export default Home;

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#F8F9FA',
  },
  header: {
    paddingHorizontal: 16,
    paddingTop: 40,
    paddingBottom: 8,
    backgroundColor: '#FFFFFF',
  },
  logoText: {
    fontSize: 24,
    fontWeight: 'bold', 
    color: '#FF4757', 
    marginBottom: 12,
  },
  searchBar: {
    backgroundColor: '#F1F2F6',
    paddingVertical: 10,
    paddingHorizontal: 16,
    borderRadius: 8, 
    fontSize: 16,
  },
  categoryContainer: {
    paddingVertical: 12,
    paddingLeft: 16,
    backgroundColor: '#FFFFFF',
    borderBottomWidth: 1, 
    borderBottomColor: '#E4E7EB',
  },
  categoryButton: {
    paddingHorizontal: 16,
    paddingVertical: 8,
    borderRadius: 20,
    backgroundColor: '#F1F2F6',
    marginRight: 8, 
  },
  categoryButtonActive: {
    backgroundColor: '#FF4757',
  },
  categoryText: {
    fontSize: 14,
    fontWeight: '600',
    color: '#57606F',
  },
  categoryTextActive: {
    color: '#FFFFFF',
  },
  feedContainer: {
    padding: 16, 
  },
  card: {
    backgroundColor: '#FFFFFF',
    borderRadius: 12,
    marginBottom: 16,
    overflow: 'hidden',
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.1,
    shadowRadius: 4,
    elevation: 3, 
  },
  cardImage: {
    width: '100%', // CSS width
    height: 180, // CSS height
    objectFit: 'cover',
  },
  cardDetails: {
    padding: 12,
  },
  cardName: {
    fontSize: 18,
    fontWeight: '700',
    color: '#2F3542',
    marginBottom: 4,
  },
  cardMeta: {
    flexDirection: 'row', // CSS display: flex with flex-direction: row
    alignItems: 'center', // CSS align-items: center
  },
  cardRating: {
    fontSize: 14,
    fontWeight: '600',
    color: '#FFA502',
  },
  cardDot: {
    marginHorizontal: 6,
    color: '#A4B0BE',
  },
  cardTime: {
    fontSize: 14,
    color: '#57606F',
  },
  cardPrice: {
    fontSize: 14,
    color: '#57606F',
    fontWeight: '600',
  },
});


